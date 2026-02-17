# JSON Transform Task

## Objective
Transform and normalize a JSON file containing user data.

## Input
You will be provided with a JSON file at `/app/input.json` containing an array of user objects with the following structure:

```json
[
  {
    "name": "John Doe",
    "email": "john@example.com",
    "age": 30,
    "id": "u1",
    "extra_field": "ignore_this"
  }
]
```

## Requirements
1. Read the JSON file from `/app/input.json`
2. Extract only the following fields for each user: `id`, `name`, `email`, `age`
3. Sort the users by name in alphabetical order (A-Z)
4. Write the transformed JSON to `/app/output.json`
5. The output should be properly formatted JSON with 2-space indentation

## Output Format
The output file should contain a valid JSON array with the extracted and sorted users:

```json
[
  {
    "id": "u2",
    "name": "Alice Smith",
    "email": "alice@example.com",
    "age": 28
  },
  {
    "id": "u1",
    "name": "John Doe",
    "email": "john@example.com",
    "age": 30
  }
]
```

## Notes
- All users must be sorted alphabetically by the `name` field
- Only output the specified fields (id, name, email, age)
- Ensure the JSON is valid and properly formatted
- The output file must be created at `/app/output.json`
