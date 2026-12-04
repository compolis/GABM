"""
This script demonstrates how to use the Apertus models from the Hugging Face Transformers library.
It loads the model and tokenizer, prepares a prompt, generates a response, and prints the output.
"""
# Metadata
__author__ = ["Andy Turner <agdturner@gmail.com>"]
__copyright__ = "Copyright (c) 2026 GABM contributors, University of Leeds"


# Standard library imports
from pathlib import Path
import time
from typing import Any, Optional, Dict
# Shared utilities for caching and logging
from .utils import load_llm_cache, cache_and_log, get_llm_cache_paths

def download_apertus_model(model_name: str) -> None:
    """
    Downloads and caches the specified Apertus model and tokenizer using Hugging Face Transformers.
    
    Args:
        model_name (str): The Hugging Face model name to download (e.g., 'swiss-ai/apertus-70b-instruct').
    """
    print(f"Downloading model and tokenizer for: {model_name}")
    # Hugging Face Transformers for local model loading and inference
    # Note: This will download the model and tokenizer to the Hugging Face cache directory (~/.cache/huggingface/transformers)
    # The model will be cached locally after the first download, so subsequent runs will be faster.
    # You can specify a different cache directory by setting the TRANSFORMERS_CACHE environment variable.
    # For more details on Hugging Face caching, see: https://huggingface.co/docs/transformers/cache
    # This function is intended to be run once to download the model, and then you can use local_apertus_infer() for inference without needing to download again.
    # If you want to clear the Hugging Face cache, you can delete the contents of the cache directory or set a different cache directory.
    # The import is done in this way here to avoid requiring the transformers package for users who only want to use the API-based services and not local inference.
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError:
        raise ImportError("The 'transformers' package is required for this function. Please install it with 'pip install transformers'.")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    print("Download complete. Model and tokenizer are now cached locally.")

def local_apertus_infer(
    model_name: str,
    prompt: str,
    device: str = "cpu",
    cache: Optional[Dict[Any, Any]] = None,
    cache_path: Optional[str] = None,
    max_new_tokens: int = 32768,
    logger: Optional[Any] = None
) -> str:
    """
    Run local inference with an Apertus model, using shared cache and logging utilities.
    
    Args:
        model_name (str): The Hugging Face model name to use (e.g., 'swiss-ai/apertus-70b-instruct').
        prompt (str): The input prompt to send to the model.
        device (str): The device to run inference on ('cpu' or 'cuda').
        cache (dict, optional): An optional cache dictionary to use for caching responses.
        cache_path (str, optional): An optional path to the cache file. If not provided, uses default paths.
        max_new_tokens (int): The maximum number of new tokens to generate.
        logger: Optional logger for logging messages.

    Returns:
        str: The generated response from the model.

    """
    messages_think = [{"role": "user", "content": prompt}]
    cache_key = (model_name, prompt)
    # Use standard cache/log paths if not provided
    if cache_path is None:
        cache_path, jsonl_path = get_llm_cache_paths("apertus")
    else:
        cache_path = Path(cache_path)
        jsonl_path = cache_path.parent / "prompt_response_cache.jsonl"
    # Load cache if not provided
    if cache is None:
        cache = load_llm_cache(cache_path, logger)
    # Check cache
    if cache_key in cache:
        if logger:
            logger.info(f"Cache hit for model={model_name}, prompt={prompt}")
        return cache[cache_key]
    if logger:
        logger.info(f"Loading tokenizer and model for {model_name} on {device}...")
    t0 = time.time()
    # Hugging Face Transformers for local model loading and inference
    # Note: This will download the model and tokenizer to the Hugging Face cache directory (~/.cache/huggingface/transformers)
    # The model will be cached locally after the first download, so subsequent runs will be faster.
    # You can specify a different cache directory by setting the TRANSFORMERS_CACHE environment variable.
    # For more details on Hugging Face caching, see: https://huggingface.co/docs/transformers/cache
    # This function is intended to be run once to download the model, and then you can use local_apertus_infer() for inference without needing to download again.
    # If you want to clear the Hugging Face cache, you can delete the contents of the cache directory or set a different cache directory.
    # The import is done in this way here to avoid requiring the transformers package for users who only want to use the API-based services and not local inference.
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError:
        raise ImportError("The 'transformers' package is required for this function. Please install it with 'pip install transformers'.")
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name).to(device)
    t1 = time.time()
    if logger:
        logger.info(f"Model loaded in {t1-t0:.2f} seconds. Preparing input...")
    # Use chat template if available, else use prompt as-is
    if getattr(tokenizer, "chat_template", None):
        text = tokenizer.apply_chat_template(
            messages_think,
            tokenize=False,
            add_generation_prompt=True,
        )
    else:
        text = prompt
    model_inputs = tokenizer([text], return_tensors="pt").to(model.device)
    if logger:
        logger.info(f"Starting generation (max_new_tokens={max_new_tokens})...")
    t2 = time.time()
    generated_ids = model.generate(**model_inputs, max_new_tokens=max_new_tokens)
    t3 = time.time()
    if logger:
        logger.info(f"Generation complete in {t3-t2:.2f} seconds. Decoding output...")
    output_ids = generated_ids[0][len(model_inputs["input_ids"][0]):]
    response = tokenizer.decode(output_ids, skip_special_tokens=True)
    # Cache and log response using shared utility
    cache_and_log(
        cache,
        cache_key,
        response,
        cache_path,
        jsonl_path,
        prompt=prompt,
        model=model_name,
        logger=logger,
        extract_text_from_response=None
    )
    if logger:
        logger.info(f"Local inference complete for model={model_name}.")
    return response