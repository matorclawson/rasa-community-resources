.DEFAULT_GOAL := help
.PHONY: help run download
help:
	@echo "Speechmatics speech input, Rasa REST text reply, fictional SilverLake mock. No speech output is configured."
run:
	LITELLM_LOCAL_MODEL_COST_MAP=True RASA_TELEMETRY_ENABLED=false uv run --locked python run_demo.py --port 5005
download:
	$(MAKE) -C ../../../examples/jack-henry-silverlake download
