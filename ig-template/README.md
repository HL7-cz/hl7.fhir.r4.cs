# HL7 Czech language pack template

Local child of `fhir2.base.template`, using the colours and HL7 Czech logo
shared by Czech HL7 publications. The base template supplies multilingual
navigation, page rendering and build scripts.

Edit files here, not in the generated root `template/` directory.
The header uses the HL7 Czech logo; additional sponsor logos require a
project-specific attribution.

## Local base template development

The child template contains only Czech branding. Interface translations,
artifact table markup and JavaScript are inherited from the base template.
Do not copy those files into this child: they would override base fixes.

For local testing, `ig.ini` selects `#ig-template` and maps
`fhir2.base.template` to the absolute path of the local `ig-template-base2`
checkout. This requires `"allow-template-overrides": true` in the user's
`~/.fhir/fhir-settings.json` (already enabled on the development machine).

The local mapping is ignored by CI. CI resolves `fhir2.base.template#current`
from `package/package.json`; local base changes become available there only
when included in that published package. Other developers must adjust or
remove the machine-specific mapping in `ig.ini`.
