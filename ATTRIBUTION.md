# Attribution

- Evaluation cases in `scenarios.json` are original synthetic fixtures released under the repository's MIT license. They contain no patient records or retinal images.
- The optional [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) advisor is Apache 2.0. The corresponding [Ollama variant's license](https://ollama.com/library/qwen2.5%3A0.5b-instruct/blobs/832dd9e00a68) is also Apache 2.0.
- The optional real prediction tool calls [Retina Serve](https://github.com/saif06910/retina-serve). With its research model loaded, it serves the [Retina Shift CNN](https://github.com/saif06910/retina-shift), trained on RetinaMNIST (CC BY 4.0 per [MedMNIST](https://medmnist.com/)). Those weights and images are generated or downloaded in the sibling project.
