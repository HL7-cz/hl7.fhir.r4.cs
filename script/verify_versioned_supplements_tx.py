#!/usr/bin/env python3
"""Read-only terminology operation tests for the AdministrativeGender version pilot.

Resources sent in tx-resource are scoped to each operation; this script never creates,
updates or installs resources on the server. It does not run the IG Publisher.
"""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import urllib.error
import urllib.request

from generate_versioned_supplements import digest, plan


def value(parameter):
    return next((v for k, v in parameter.items() if k.startswith("value")), None)


def parameters(resource):
    return {p["name"]: value(p) for p in resource.get("parameter", []) if "part" not in p}


def used_supplements(resource):
    result = []
    def walk(item):
        if isinstance(item, dict):
            if item.get("name") == "used-supplement":
                result.append(value(item))
            for child in item.values():
                walk(child)
        elif isinstance(item, list):
            for child in item:
                walk(child)
    walk(resource)
    return result


def cases(root, cache, manifest):
    _, report = plan(root, cache, manifest)
    base = report["targets"][0]
    newer = report["targets"][1] if len(report["targets"]) > 1 else None
    code_systems = []
    for target in report["targets"]:
        base_path = cache / target["sourcePackage"] / "package" / "CodeSystem-administrative-gender.json"
        source = json.loads(base_path.read_text())
        # Only fields common to the R4 CodeSystem model are needed for this pilot.
        code_systems.append({key: source[key] for key in (
            "resourceType", "id", "url", "version", "name", "status", "caseSensitive", "content", "concept")})
    packs = [target["resource"] for target in report["targets"]]
    url = base["source"].split("|", 1)[0]
    def request(operation, version=None, supplements=packs, wrong_required=False):
        params = [{"name": "displayLanguage", "valueCode": "cs"}]
        if operation != "$expand":
            params += [{"name": "system", "valueUri": url}, {"name": "code", "valueCode": "male"}]
        if operation == "$lookup":
            if version:
                params.append({"name": "version", "valueString": version})
        else:
            include = {"system": url}
            if version:
                include["version"] = version
            params.append({"name": "valueSet", "resource": {"resourceType": "ValueSet", "status": "active",
                "url": "https://hl7.cz/fhir/langs/cs/ValueSet/administrative-gender-version-pilot",
                "compose": {"include": [include]}}})
            if operation == "$validate-code":
                if version:
                    params.append({"name": "systemVersion", "valueString": version})
                params.append({"name": "display", "valueString": "muž"})
                params.append({"name": "lenient-display-validation", "valueBoolean": False})
        if wrong_required:
            params.append({"name": "useSupplement", "valueCanonical": base["outputCanonical"] + "|" + base["resource"]["version"]})
        params += [{"name": "tx-resource", "resource": resource} for resource in code_systems + supplements]
        return {"resourceType": "Parameters", "parameter": params}
    result = []
    for target in report["targets"]:
        version = target["source"].rsplit("|", 1)[1]
        for operation in ("$lookup", "$expand", "$validate-code"):
            result.append({"id": operation[1:] + "-" + version, "path":
                ("CodeSystem/" if operation == "$lookup" else "ValueSet/") + operation,
                "kind": operation[1:], "sourceVersion": version, "supplement": target["outputCanonical"],
                "request": request(operation, version)})
    result.append({"id": "expand-default", "path": "ValueSet/$expand", "kind": "expand-default",
                   "request": request("$expand")})
    if newer is not None:
        newer_version = newer["source"].rsplit("|", 1)[1]
        result.append({"id": "lookup-wrong-version-pack", "path": "CodeSystem/$lookup", "kind": "wrong-pack",
                       "sourceVersion": newer_version, "request": request("$lookup", newer_version, [packs[0]])})
        result.append({"id": "validate-wrong-version-pack", "path": "ValueSet/$validate-code", "kind": "wrong-display",
                       "sourceVersion": newer_version, "request": request("$validate-code", newer_version, [packs[0]])})
        result.append({"id": "expand-wrong-required-pack", "path": "ValueSet/$expand", "kind": "wrong-required",
                       "sourceVersion": newer_version, "request": request("$expand", newer_version, wrong_required=True)})
    return result, report


def evaluate(case, status, response, report):
    kind = case["kind"]
    params = parameters(response)
    evidence = {"httpStatus": status, "responseType": response.get("resourceType"),
                "usedSupplements": used_supplements(response)}
    if kind == "wrong-required":
        assert status >= 400 or response.get("resourceType") == "OperationOutcome", response
        assert report["targets"][0]["outputCanonical"] in json.dumps(response), response
        return evidence
    assert status == 200 and response.get("resourceType") != "OperationOutcome", response
    if kind in ("lookup", "wrong-pack"):
        evidence.update(version=params.get("version"), display=params.get("display"))
        assert params.get("version") == case["sourceVersion"], params
        assert params.get("display") == ("Male" if kind == "wrong-pack" else "muž"), params
    elif kind in ("validate-code", "wrong-display"):
        evidence.update(result=params.get("result"), message=params.get("message"),
                        version=params.get("version"), display=params.get("display"))
        assert params.get("version") == case["sourceVersion"], response
        assert params.get("result") is (kind == "validate-code"), response
        if kind == "validate-code":
            assert params.get("display") == "muž", response
    else:
        assert response.get("resourceType") == "ValueSet", response
        expansion = response["expansion"]
        concepts = expansion.get("contains", [])
        assert len(concepts) == 4, concepts
        assert {c["code"]: c["display"] for c in concepts} == {
            "male": "muž", "female": "žena", "other": "jiné", "unknown": "neznámé"}, concepts
        versions = {c["version"] for c in concepts if c.get("version")}
        versions.update(value(p).rsplit("|", 1)[1] for p in expansion.get("parameter", [])
                        if p["name"] == "used-codesystem" and isinstance(value(p), str)
                        and value(p).startswith(report["targets"][0]["source"].split("|", 1)[0] + "|"))
        assert len(versions) == 1, versions
        selected = next(iter(versions));evidence["sourceVersion"] = selected
        if kind == "expand":
            assert selected == case["sourceVersion"], selected
            supplement = case["supplement"]
        else:
            supplement = next(t["outputCanonical"] for t in report["targets"] if t["source"].endswith("|" + selected))
        used = evidence["usedSupplements"]
        assert any(isinstance(v, str) and v.split("|", 1)[0] == supplement for v in used), used
    if kind == "lookup":
        assert any(isinstance(v, str) and v.split("|", 1)[0] == case["supplement"]
                   for v in evidence["usedSupplements"]), evidence
    return evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--server", default="https://tx.fhir.org/r4")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--prepare-only", action="store_true")
    parser.add_argument("--evaluate-only", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    tests, report = cases(root, Path.home() / ".fhir/packages", root / "translation-manifest.json")
    args.work.mkdir(parents=True, exist_ok=True)
    results = []
    for case in tests:
        request_file = args.work / (case["id"] + ".request.json")
        response_file = args.work / (case["id"] + ".response.json")
        status_file = args.work / (case["id"] + ".status")
        if not args.evaluate_only:
            request_file.write_text(json.dumps(case["request"], ensure_ascii=False))
        if args.prepare_only:
            print(case["id"] + "\t" + args.server.rstrip("/") + "/" + case["path"])
            continue
        if not args.evaluate_only:
            request = urllib.request.Request(args.server.rstrip("/") + "/" + case["path"],
                data=request_file.read_bytes(), headers={"Content-Type": "application/fhir+json", "Accept": "application/fhir+json"}, method="POST")
            try:
                with urllib.request.urlopen(request, timeout=45) as response:
                    response_file.write_bytes(response.read());status_file.write_text(str(response.status))
            except urllib.error.HTTPError as error:
                response_file.write_bytes(error.read());status_file.write_text(str(error.code));error.close()
        try:
            if json.loads(request_file.read_text()) != case["request"]:
                raise ValueError("Stored request differs from the current manifest or translations; rerun the live request")
            evidence = evaluate(case, int(status_file.read_text()), json.loads(response_file.read_text()), report)
            results.append({"case": case["id"], "passed": True,
                            "requestSha256": digest(request_file.read_bytes()),
                            "responseSha256": digest(response_file.read_bytes()), **evidence})
        except (AssertionError, KeyError, ValueError, OSError, StopIteration) as error:
            results.append({"case": case["id"], "passed": False, "error": str(error)[:2500]})
    if args.prepare_only:
        return 0
    result = {"checkedAtUtc": datetime.now(timezone.utc).isoformat(), "server": args.server,
              "manifestSha256": report["manifestSha256"],
              "translationSha256": [t["translationSha256"] for t in report["targets"]],
              "fhirVersion": report["fhirVersion"],
              "mode": "read-only terminology operations with FHIR-context-checked manifest sources and supplements in request-scoped tx-resource; no installation",
              "results": results, "passed": sum(r["passed"] for r in results), "total": len(results)}
    (root / "docs/versioned-supplement-tx-verification.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if all(r["passed"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
