# 2.3 · Return structured output

## Goal

Ask for typed fields and validate business rules before other code uses the result.

## Recording beats

**Open with:** Valid JSON can still contain an invalid decision. Check both shape and meaning.

1. **Explain the idea.** A schema defines the expected fields and types.
2. **Build the mental model.** Structured output asks the model to return data that follows the schema.
3. **State the boundary.** Application validation checks allowed values and business rules after parsing.
4. **Show it.** Use `TravelQuestion` in `src/travel_policy/structured.py` to classify a question, then show a separate rule check.

## On-screen code

`src/travel_policy/structured.py` defines a Pydantic schema and uses `with_structured_output`.

Run `uv run travel-policy classify 'Can I claim a taxi?'`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`return-structured-output.excalidraw`](diagrams/return-structured-output.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Validate the shape of structured output, then validate its meaning in application code.

**Accessible description:** Model output passes through schema validation and business-rule validation before being accepted or sent for human review.

## Practice

Classify one travel question, then try an unsupported category and inspect the validation path.

**Success check:** A valid schema response is accepted; a disallowed business value is not silently acted on.

## Close and transition

Now the agent can ask the application to perform a narrow read-only action.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `2.3 Return structured output`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
