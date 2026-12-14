# Whisper

[![Open in Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/JohnJoel4/Whisper/blob/main/notebooks/Whisper_Experiment.ipynb)

## Overview

Transcribes speech audio to text. The notebook uses a small pretrained Whisper checkpoint and a public LibriSpeech sample.

- **Task:** Speech recognition
- **Pretrained checkpoint:** `openai/whisper-tiny via Transformers`
- **Training:** This project uses existing pretrained weights for inference. It does not train or fine-tune the model.
- **Experiment notebook:** [Open in Google Colab](https://colab.research.google.com/github/JohnJoel4/Whisper/blob/main/notebooks/Whisper_Experiment.ipynb)

## Run the experiment

1. Open the Colab badge above.
2. Connect to your own Colab runtime. Select a GPU runtime when recommended and available.
3. Run the notebook cells from top to bottom.
4. Try additional inputs and prompts, then record the outputs and observations.

## What to investigate

- What does the model predict or generate?
- How does its output change across different inputs?
- How long does inference take in your runtime?
- What are its failure cases and practical limitations?

## Recorded sample transcription (one audio clip)

The recorded run used the `openai/whisper-tiny` checkpoint through the Transformers automatic-speech-recognition pipeline on the notebook's short LibriSpeech sample.

**Whisper transcription:**

> Mr. Quilter is the apostle of the middle classes and we are glad to welcome his gospel.

**Reference transcript:**

> MISTER QUILTER IS THE APOSTLE OF THE MIDDLE CLASSES AND WE ARE GLAD TO WELCOME HIS GOSPEL

**Observed result:** The words match apart from the reference spelling out “MISTER” while Whisper outputs the abbreviation “Mr.” The capitalization and final punctuation also differ. This is a strong qualitative match for this one short sample.

- **Model checkpoint loaded:** The screenshot shows the 151 MB model weights downloaded and all 167 weight-loading steps completed.
- **Run reference:** [Saved Whisper notebook Gist](https://gist.github.com/JohnJoel4/8b1ebe30fe6c8e70a0bde95086b33ab0)

**Interpretation:** This is a single-clip smoke test, not a dataset-level evaluation. No word error rate (WER), accuracy, or inference-time benchmark is claimed. A proper WER evaluation requires running the model across a larger labeled audio set with a documented text-normalization policy.

**Runtime note:** The screenshot shows a warning about unauthenticated requests to the model hub; the download and inference nevertheless completed in the displayed run. A Hub token may be configured privately in Colab for higher request limits. Never paste a token into a public notebook or commit it to GitHub.

## Limitations

Whisper transcription quality varies with audio quality, accents, noise, language, and recording length. Always review important transcripts.

## Model source

The notebook downloads the pretrained checkpoint from its upstream model repository when needed. Review the model card, license, and terms before redistribution or commercial use.

## Project status

The notebook contains a reproducible pretrained-inference workflow. A qualitative single-clip transcription result is documented below; dataset-level evaluation remains future work.
