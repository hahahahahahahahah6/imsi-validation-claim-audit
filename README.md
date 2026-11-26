# Subscriber-identity claim audit

This offline static tool audits documented subscriber-identity claims against Python source evidence. It does not execute scanned code.

```
imsi-validation-claim-audit audit [repo] [--fail-on high|medium] [--ignore PREFIX] [--json] [--verbose]
python3 -m imsi_validation_claim_audit audit [repo]
```

The default threshold is high; findings at or above the threshold return exit code 2, while usage and I/O errors return 1. A passing audit returns 0. Test-only evidence lowers a positive finding to medium.

```
documented-imsi-validation-claim-false
documented-no-imsi-validation-claim-false
```

## Limitations

A compact call only strips separators and surrounding whitespace and changes case.

A split call only divides the number into its parts.

An info call only returns data about the number.

A device identifier call concerns a different identifier.

A dialable number call concerns a different identifier.

A SIM serial call concerns a different identifier.

A subscriber lookup retrieves a record rather than judging the string.

The validators package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

There is no check digit: 310150123456789 and 310150123456788 both pass.

The network code is not registry-checked: 310999123456789 passes with an unknown network code.

A fourteen-digit number also passes.

Spaces and hyphens are stripped before judging.

The library does not strip an IMSI prefix: letters fail the digit leg.

The library does not establish assignment or subscriber existence.

An unknown country code fails: 439011234567890 is rejected.

A regular expression checks a pattern rather than the full library judgement.

A length check alone omits the country-code leg.

A digit-only check alone omits the country-code leg.

```
validate imsi
```

The bare phrase above can describe a manual runbook step.

```
imsi validation
```

The bare phrase above can describe a roadmap feature.

```
imsi validator
```

The bare phrase above can describe a hosted web page.

```
imsi check
```

The bare phrase above can describe a field-presence lint rule.

```
check imsi
```

The bare phrase above can describe a manual runbook step.

```
verify imsi
```

The bare phrase above can describe a visual subscriber confirmation.

```
imsi code validation
```

The bare phrase above can describe a field-presence check.

```
valid imsi
```

The bare phrase above can appear as example output.

```
imsi is valid
```

The bare phrase above can appear as example output.

```
imsi is invalid
```

The bare phrase above can appear as example error text.

```
imsi validity
```

The bare phrase above can name a configuration flag or column.

```
imsi format validation
```

The bare phrase above can describe a format without code.

```
validate imsi number
```

The bare phrase above can describe a shape-only check.

```
imsi number validation
```

The bare phrase above can name a specification section.

```
validate imsi code
```

The bare phrase above can describe a manual runbook step.

```
check imsi code
```

The bare phrase above can describe a manual runbook step.

```
validate imsi15
```

The bare phrase above can describe a manual runbook step.

```
imsi15 validation
```

The bare phrase above can name a specification section.

```
imsi number check
```

The bare phrase above can name a provisioning checklist item.

```
imsi validation
```

The bare phrase above can describe a result from an external platform.

```
imsi
```

The bare phrase above alone names a subscriber identity without judging it.

```
imsi number
```

The bare phrase above alone names a number without judging it.

```
validate identifier
```

The bare phrase above does not identify the relevant number family.

```
subscriber
```

The bare phrase above alone does not claim a judgement.

```
sim
```

The bare phrase above alone does not claim a judgement.

```
mcc
```

The bare phrase above alone does not claim a judgement.

```
mnc
```

The bare phrase above alone does not claim a judgement.

```
msin
```

The bare phrase above alone does not claim a judgement.

## Differentiation

The generic validation family covers a separate capability.

The ISBN-validation family covers a separate capability.

The ISSN-validation family covers a separate capability.

The IBAN-validation family covers a separate capability.

The UUID-validation family covers a separate capability.

The semver-validation family covers a separate capability.

The MAC-address-validation family covers a separate capability.

The BIC-validation family covers a separate capability.

The cron-expression-validation family covers a separate capability.

The cron-expression-description family covers a separate capability.

The scheduled-execution family covers a separate capability.

The date-validation family covers a separate capability.

The timeout family covers a separate capability.

The payment-processing family covers a separate capability.

The credit-card-extraction family covers a separate capability.

The auth family covers a separate capability.

The password-hashing family covers a separate capability.

The password-generation family covers a separate capability.

The PDF-encryption family covers a separate capability.

The email-sending family covers a separate capability.

The SMS-sending family covers a separate capability.

The document-extraction family covers a separate capability.

The barcode-scanning family covers a separate capability.

The email-validation family covers a separate capability.

The phone-validation family covers a separate capability.

The password-strength family covers a separate capability.

The JSON-Schema-validation family covers a separate capability.

The credit-card-validation family covers a separate capability.

The domain-validation family covers a separate capability.

The URL-validation family covers a separate capability.

The IP-validation family covers a separate capability.

The JSON-parsing family covers a separate capability.

The regex family covers a separate capability.

The URL-parsing family covers a separate capability.

The URL-fetching family covers a separate capability.

The DNS family covers a separate capability.

The barcode-generation family covers a separate capability.

The account-extraction family covers a separate capability.

The VIN-extraction family covers a separate capability.

The VIN-decoding family covers a separate capability.

The VIN-history-lookup family covers a separate capability.

The hex-color-validation family covers a separate capability.

The ORCID-validation family covers a separate capability.

The ISNI-validation family covers a separate capability.

The DOI-validation family covers a separate capability.

The CASRN-validation family covers a separate capability.

The SEDOL-validation family covers a separate capability.

The ISIN-validation family covers a separate capability.

The ISIN-record-query family covers a separate capability.

The ISIN-extraction family covers a separate capability.

The CUSIP-validation family covers a separate capability.

The IMEI-validation family covers a separate capability.

The MEID-validation family covers a separate capability.

The ESN-validation family covers a separate capability.

The ISMN-validation family covers a separate capability.

The ISAN-validation family covers a separate capability.

The GRid-validation family covers a separate capability.

The EAN-validation family covers a separate capability.

The generic-serial-number family covers a separate capability.

The FIGI-validation family covers a separate capability.

The FIGI-record-query family covers a separate capability.

The FIGI-extraction family covers a separate capability.

The ISRC-validation family covers a separate capability.

The Ethereum-address-validation family covers a separate capability.

The Binance-Smart-Chain-address-validation family covers a separate capability.

The Tron-address-validation family covers a separate capability.

The Litecoin-address-validation family covers a separate capability.

The Dogecoin-address-validation family covers a separate capability.

The bitcoin-address-validation family covers a separate capability.

The transaction-hash-validation family covers a separate capability.

The private-key-validation family covers a separate capability.

The block-explorer family covers a separate capability.

The address-generation family covers a separate capability.

The address-extraction family covers a separate capability.

The payment-receipt family covers a separate capability.

The spreadsheet-reading family covers a separate capability.

The spreadsheet-generation family covers a separate capability.

The Word-reading family covers a separate capability.

The Word-generation family covers a separate capability.

The presentation-reading family covers a separate capability.

The presentation-generation family covers a separate capability.

The PDF-extraction family covers a separate capability.

The PDF-generation family covers a separate capability.

The PDF-merging family covers a separate capability.

The PDF-splitting family covers a separate capability.

The PDF-rotation family covers a separate capability.

The PDF-form-filling family covers a separate capability.

The PDF-watermarking family covers a separate capability.

The PDF-redaction family covers a separate capability.

The PDF-compression family covers a separate capability.

The PDF-annotation family covers a separate capability.

The table-extraction family covers a separate capability.

The OCR family covers a separate capability.

The document-data-extraction family covers a separate capability.

The e-signature family covers a separate capability.

The screen-recording family covers a separate capability.

The video-generation family covers a separate capability.

The QR-generation family covers a separate capability.

The audio-mixing family covers a separate capability.

The audio-generation family covers a separate capability.

The audio-editing family covers a separate capability.

The audio-source-separation family covers a separate capability.

The speech-recognition family covers a separate capability.

The speech-synthesis family covers a separate capability.

The noise-reduction family covers a separate capability.

The music-generation family covers a separate capability.

The music-transcription family covers a separate capability.

The InChI family covers a separate capability.

The SMILES family covers a separate capability.

The EC-number family covers a separate capability.

The UN-transport-number family covers a separate capability.

The PubChem-query family covers a separate capability.

The chemical-structure-validation family covers a separate capability.

The other-chemical-identifiers family covers a separate capability.

The container-number-reading family covers a separate capability.

The carrier-registry family covers a separate capability.

The BIC-shipowner-code family covers a separate capability.

The container-size-type family covers a separate capability.

The container-number-generation family covers a separate capability.

The ISO-6346-validation family covers a separate capability.

The library-record-fetching family covers a separate capability.

The library-identifier-registration family covers a separate capability.

The cataloguing family covers a separate capability.

The OCLC-WorldCat family covers a separate capability.

The library-agency-listing family covers a separate capability.

The ISIL-validation family covers a separate capability.

The IMO-validation family covers a separate capability.

The MMSI-validation family covers a separate capability.

The HIN-validation family covers a separate capability.

The ENI-validation family covers a separate capability.

The vessel-registry-lookup family covers a separate capability.

The AIS-tracking family covers a separate capability.

The ship-name-lookup family covers a separate capability.

