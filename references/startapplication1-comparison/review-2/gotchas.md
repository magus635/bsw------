# Review 2 helper lessons

- When composing Python regex patterns with word boundaries, use raw strings for every boundary fragment (or one raw f-string). A raw prefix followed by a regular suffix containing \b silently inserts a backspace and can falsely hide otherwise valid C definitions.
