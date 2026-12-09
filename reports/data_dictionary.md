# FDA Drug Shortage Intelligence
## Data Dictionary

### 1. Dataset Information

| Property | Description |
|---|---|
| Dataset name | FDA Drug Shortages |
| Data source | U.S. Food and Drug Administration (FDA) – openFDA |
| Data format | JSON |
| Original file format | ZIP containing JSON |
| Purpose | To document the fields and data types in the FDA drug shortage dataset. |

### 2. Main Dataset Fields

These fields describe the drug product, its manufacturer, shortage information, availability and dates.

| Field Name | Data Type | Description |
|---|---|---|
| `package_ndc` | string | This number, known as the NDC, identifies the labeler, product, and trade package size. The first segment, the labeler code, is assigned by the FDA. A labeler is any firm that manufactures (including repackers or relabelers), or distributes (under its own name) the drug. |
| `generic_name` | string | Generic name(s) of the drug product. |
| `proprietary_name` | string | Brand or trade name of the drug product. |
| `company_name` | string | Company name that makes this drug product. |
| `contact_info` | string | Contact information. |
| `presentation` | string | Drug name, form, strength, and NDC number. |
| `product_id` | string | ProductID is a concatenation of the NDC product code and SPL documentID. |
| `update_type` | string | Type of update. |
| `availability` | string | Availability Information. |
| `related_info` | string | Specific availability information for the presentation. |
| `related_info_link` | string | FDA resources and links. |
| `resolved_note` | string | Information related to the resolved status of the presentation. |
| `shortage_reason` | string | Reason for shortage of the presentation. |
| `therapeutic_category` | array of strings | Therapeutic category. |
| `dosage_form` | string | The drug’s dosage form. There is no standard, but values may include terms like `tablet` or `solution for injection`. |
| `strength` | array of strings | Drug strength. |
| `status` | string | Presentation shortage status. |
| `update_date` | string | Date of update for the presentation. |
| `change_date` | string | Date of change for the presentation. |
| `discontinued_date` | string | Date the presentation was discontinued. |
| `initial_posting_date` | string | Date the presentation was added to the public website. |

### 3. Nested openFDA Fields

The `openfda` object contains additional drug product information. The fields below are represented as arrays of strings in the source data dictionary.

| Field Name | Data Type | Description |
|---|---|---|
| `brand_name` | array of strings | Brand or trade name of the drug product. |
| `dosage_form` | array of strings | The drug’s dosage form. There is no standard, but values may include terms like `tablet` or `solution for injection`. |
| `is_original_packager` | array of strings | Whether or not the drug has been repackaged for distribution. |
| `manufacturer_name` | array of strings | Name of manufacturer or company that makes this drug product, corresponding to the labeler code segment of the NDC. |
| `nui` | array of strings | Unique identifier applied to a drug concept within the National Drug File Reference Terminology (NDF-RT). |
| `original_packager_product_ndc` | array of strings | This NDC identifies the original packager. |
| `package_ndc` | array of strings | This number, known as the NDC, identifies the labeler, product, and trade package size. The first segment, the labeler code, is assigned by the FDA. A labeler is any firm that manufactures (including repackers or relabelers), or distributes (under its own name) the drug. |
| `pharm_class_cs` | array of strings | Chemical structure classification of the drug product’s pharmacologic class. Takes the form of the classification, followed by `[Chemical/Ingredient]`. |
| `pharm_class_epc` | array of strings | Established pharmacologic class associated with an approved indication of an active moiety (generic drug) that the FDA has determined to be scientifically valid and clinically meaningful. |
| `pharm_class_moa` | array of strings | Mechanism of action of the drug—molecular, subcellular, or cellular functional activity—of the drug’s established pharmacologic class. |
| `pharm_class_pe` | array of strings | Physiologic effect or pharmacodynamic effect—tissue, organ, or organ system level functional activity—of the drug’s established pharmacologic class. |
| `product_ndc` | array of strings | The labeler manufacturer code and product code segments of the NDC number, separated by a hyphen. |
| `product_type` | array of strings | Type of drug product. |
| `route` | array of strings | The route of administration of the drug product. |
| `rxcui` | array of strings | The RxNorm Concept Unique Identifier. RxCUI is a unique number that describes a semantic concept about the drug product, including its ingredients, strength, and dose forms. |
| `spl_id` | array of strings | Unique identifier for a particular version of a Structured Product Label for a product. Also referred to as the document ID. |
| `spl_set_id` | array of strings | Unique identifier for the Structured Product Label for a product, which is stable across versions of the label. Also referred to as the set ID. |
| `substance_name` | array of strings | The list of active ingredients of a drug product. |
| `unii` | array of strings | Unique Ingredient Identifier, which is a non-proprietary, free, unique, unambiguous, non-semantic, alphanumeric identifier based on a substance’s molecular structure and/or descriptive information. |
| `upc` | array of strings | Universal Product Code. |

### 4. Data Type Definitions

| Data Type | Meaning |
|---|---|
| `string` | A text value. |
| `array of strings` | A collection of text values. |

### 5. Data Preparation Notes

The data dictionary describes the fields and types documented in the source file. It does not establish that every field contains a value in every record.

Before database design and analysis, the downloaded JSON data will be inspected to determine:

- Which fields are populated or missing.
- Whether nested `openfda` objects are present.
- Whether array fields contain one or multiple values.
- Whether duplicate records exist.
- Whether date values can be consistently parsed.
- Whether identifiers such as `product_id` and NDC values are consistent.

### 6. Important Distinction

The top-level `company_name` and nested `openfda.manufacturer_name` are separate fields. They will not automatically be treated as interchangeable.

Similarly, the top-level and nested `dosage_form` and `package_ndc` fields will be examined separately during data preparation.

### 7. Scope and Limitations

This dictionary documents the source fields. It does not establish that the dataset represents real-time inventory at individual pharmacies or hospitals.

Shortage status and availability information will be interpreted according to the FDA dataset and its definitions.

**Document status:** Initial source-based data dictionary  
**Last updated:** December 2026