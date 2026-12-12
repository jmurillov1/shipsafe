# Logging and error handling

Read when writing or reviewing logging, exception handling, error responses and alerts. Requirements are level 2 unless noted.

## What to log

- Authentication successes and failures (`v5.0.0-16.3.1`), failed authorization (`v5.0.0-16.3.2`), attempts to bypass controls such as validation or anti-automation (`v5.0.0-16.3.3`), unexpected errors and security control failures (`v5.0.0-16.3.4`).
- Each entry says when, where, who and what (`v5.0.0-16.2.1`), with UTC timestamps (`v5.0.0-16.2.2`), in a format the log processor can read (`v5.0.0-16.2.4`).

## What not to log

- Credentials, tokens, session ids, keys, full card numbers or other data its protection level forbids (`v5.0.0-16.2.5`). Log an identifier or a masked value instead.
- Raw user input. Encode it, neutralizing line breaks and control characters, to prevent log injection (`v5.0.0-16.4.1`).

## Errors

- Return a generic message to the caller, with a correlation id, and keep the detail in the log (`v5.0.0-16.5.1`). Never return stack traces, queries or internal paths.
- Fail closed. If validation or an external call fails, do not carry on with the operation (`v5.0.0-16.5.3`). Degrade safely when a dependency is unavailable (`v5.0.0-16.5.2`).
- Catch everything at the outermost layer, so an error neither leaks nor stops the application (`v5.0.0-16.5.4`, level 3).
- Set timeouts and limits on external calls and resources.

## Protect and watch

- Logs cannot be read or changed by unauthorized users (`v5.0.0-16.4.2`) and are sent to a separate system (`v5.0.0-16.4.3`).
- Alert on repeated authentication failures and on security control failures.
