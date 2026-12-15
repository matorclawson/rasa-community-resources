# Rasa + Jack Henry SilverLake + Speechmatics: speak a bank question, inspect the text reply

Prepared source only. No full Speechmatics bank run is claimed yet.

This separate Rasa Pro 3.22.0rc1 release-candidate profile uses native Speechmatics
Agent STT for speech input and the existing fictional bank host through Rasa's
REST text channel. It has no speech output and no second speech vendor. OpenAI
plans tool calls. This is not a browser or telephone voice-channel acceptance.

The caller feed will reuse continuous PCM silence between utterances, as documented
by the existing scripts/case_builds/voice_driver.py. That driver's old browser_audio
transport is not reused or represented as an rc1 result. The four retained synthetic
WAVs are test inputs, not a fresh speech-generation request. Recognition, text tool
results and journal effects must be checked separately before claiming a result.

The rc1 lock and native factory/configuration checks are still pending for this
new path. A separate environment and exact source proof are required. Do not use
this prepared profile as a published tutorial or as a completed demo.
