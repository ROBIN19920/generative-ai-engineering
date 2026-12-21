# Introduction to structured output

Unstructured output is prose whose exact shape can vary. Structured output is data organized into named fields and types, such as a dictionary containing a resume candidate’s name, skills, and experience. A predictable shape lets ordinary application code consume model results without brittle text splitting.

Common uses include extracting resume details, classifying smartphone reviews, populating API responses, and returning arguments for tools such as a calculator. Agents and tools need stable fields so that downstream code can validate and act on model decisions.

The flow is: prompt and schema → model → structured result → application. Native structured output delegates schema shaping to model/provider capabilities. An output parser instead processes a generated response and is useful when the provider lacks native support or when a chain explicitly needs post-processing. Neither approach removes the need to handle malformed output, missing facts, or model errors.
