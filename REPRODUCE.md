# CohortFrame · Reproducibility exercise

**One caption overruns its scene. Which change preserves the meaning and reading time?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/cohortframe/tree/4a0988e0b12cc7cd35a12be5ae0d3a21c93d8290). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Compare the caption end with the next scene boundary. Shorten or redistribute the text, then replay both adjacent scenes.

**Boundary of the conclusion**
A successful render does not establish that a viewer can read the text.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/cohortframe/blob/4a0988e0b12cc7cd35a12be5ae0d3a21c93d8290/README.md)
- [docs/ARCHITECTURE.md](https://github.com/Albertito-AI/cohortframe/blob/4a0988e0b12cc7cd35a12be5ae0d3a21c93d8290/docs/ARCHITECTURE.md)
- [docs/SUCCESSION.md](https://github.com/Albertito-AI/cohortframe/blob/4a0988e0b12cc7cd35a12be5ae0d3a21c93d8290/docs/SUCCESSION.md)
- [docs/SECURITY.md](https://github.com/Albertito-AI/cohortframe/blob/4a0988e0b12cc7cd35a12be5ae0d3a21c93d8290/docs/SECURITY.md)

## Compare the workflow

Inspect identical short synthetic exports after a corrected title and record the stream counts, frame dimensions and duration.

Use [FFmpeg ffprobe](https://ffmpeg.org/ffprobe.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Metadata disagreements and seconds required to locate each discrepancy.
- **Scope** Verify the visible title separately. Stream metadata cannot prove the caption text.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
e2893c895e1b8ad3a1e0974f7fbbad32cf1945fdffe609f4e89cdf9c60fd319e  README.md
5770bcd529da15169966a5a4053c65cd6638d1f48f8edaa3ba8da484d710f697  docs/ARCHITECTURE.md
6c72b508cece09031cb49ec56a9e111cf1e58ef7466156958f6af753c27c82b9  docs/SUCCESSION.md
42428acda2201ed09cf4c27489b0bb91b412a111d3db33a5bec84a9b0325b61d  docs/SECURITY.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
