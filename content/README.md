# Lesson content

One folder per lesson, at the `path` given in `curriculum/manifest.yaml`:

```
content/<module-folder>/<lesson-folder>/
  brief.md          # lesson brief (templates/lesson-brief.md); approved by the Project Owner before drafting
  lesson.md         # learner-facing lesson (templates/lesson.md)
  notebook.ipynb    # Colab-compatible notebook, outputs cleared (templates/notebook.ipynb)
  quiz.yaml         # five-question self-check (templates/quiz.yaml)
  exercises.yaml    # exercise ids, levels and reference solutions (templates/exercises.yaml)
  *.svg             # small diagrams, each with alt text and a text equivalent
```

Folders are created only when a lesson reaches `brief_draft`. Status and review evidence live in the manifest, not here.
