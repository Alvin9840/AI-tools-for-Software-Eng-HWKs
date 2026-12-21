# GenAI-Assisted Test Generation Reflection

The three additional tests are in `tests/test_public_endpoints.py`:

- `test_public_add_prompt_sends_optional_fields`
- `test_public_add_prompt_empty_201_response_returns_empty_dict`
- `test_public_update_prompt_omits_unsupplied_fields`

GenAI assisted in finding boundary and request shape cases by reading the PromptClient branches. These cases include fields, on create a successful create response that contains no body and partial updates where fields that are not specified should be omitted. I examined each idea against the client implementation before writing the mocks. One assumption to keep in mind is that a 4xx response only verifies that the client propagates that response; a mocked 4xx response does not determine which payloads the live API will reject. With the real LLM enabled and VT Campus VPN connected, the first prompt version returned `match` for one of the two matching examples, `no-match` for the other matching example, and `no-match` for both non-matching examples. The false negative occurred because both answers in a matching pair violated the three-bullet constraint; the judge treated that shared violation as a reason to reject equivalence. I revised the prompt to focus on pairwise semantic equivalence and to allow equivalent answers to share the same shortcoming. On rerun, the revised prompt returned `match` for both matching examples and `no-match` for both non-matching examples. It passed all four provided samples, though repeated-run consistency beyond those samples was not measured.
