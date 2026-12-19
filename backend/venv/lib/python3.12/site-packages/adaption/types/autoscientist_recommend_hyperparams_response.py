# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["AutoscientistRecommendHyperparamsResponse", "Hyperparams"]


class Hyperparams(BaseModel):
    """Hyperparameters derived for the resolved model and effective dataset size.

    POST /autoscientist applies the same values when `hyperparams` is omitted. Overriding is not advised.
    """

    training_type: Optional[Literal["lora", "full"]] = None
    """Training strategy override.

    AutoScientist optimizes this by default; set it only when strictly necessary.
    """

    n_epochs: Optional[float] = None

    learning_rate: Optional[float] = None

    batch_size: Union[Literal["max"], int, None] = None
    """Either the literal 'max' or an integer of 1 or more.

    The allowed range depends on the base model, the training type (LoRA or full)
    and the training method (DPO is often lower than SFT); a launch with a value
    outside it is rejected with a 400 that names the range. 'max' always fits.
    Defaults to 'max'.
    """

    lora_r: Optional[float] = None

    lora_alpha: Optional[float] = None
    """Must be 1× or 2× lora_r.

    Only checked when you supply lora_r in the same request; otherwise it is
    validated against the platform default.
    """

    lora_dropout: Optional[float] = None
    """Dropout applied to the LoRA layers. Defaults to 0."""

    lora_trainable_modules: Optional[str] = None
    """'all-linear' or comma-separated module list (e.g. 'q_proj,v_proj')."""

    lr_scheduler_type: Optional[Literal["linear", "cosine"]] = None

    min_lr_ratio: Optional[float] = None

    scheduler_num_cycles: Optional[float] = None
    """Number of cosine decay cycles across training.

    Must be greater than 0. Defaults to 0.5, a single half-cycle decay from the peak
    learning rate down to the floor.
    """

    warmup_ratio: Optional[float] = None

    max_grad_norm: Optional[float] = None

    weight_decay: Optional[float] = None
    """L2 penalty applied to the weights. Defaults to 0."""

    train_on_inputs: Optional[bool] = None
    """
    Whether training loss is computed over the prompt tokens as well as the
    completion. `true` trains on the full sequence, `false` trains only on the
    completion. Omit to let the platform decide per example, which is the default.
    """

    dpo_beta: Optional[float] = None
    """Controls how much the model can deviate from the reference model.

    Lower = more aggressive updates toward preferred responses; higher = stays
    closer to reference behavior.
    """

    dpo_normalize_logratios_by_length: Optional[bool] = None
    """Normalizes log ratios by sample length during DPO loss calculation.

    Automatically set to true when simpo_gamma > 0.
    """

    rpo_alpha: Optional[float] = None
    """
    RPO loss modifier: incorporates the NLL loss on selected samples with this
    weight. Defaults to 0.0 (standard DPO loss). Mutually exclusive with simpo_gamma
    — both above 0 is rejected.
    """

    simpo_gamma: Optional[float] = None
    """
    SimPO loss modifier: adds a margin to the loss, force-enables length
    normalization, and excludes reference logits. Defaults to 0.0 (off). Raise
    dpo_beta alongside it. Mutually exclusive with rpo_alpha — both above 0 is
    rejected.
    """


class AutoscientistRecommendHyperparamsResponse(BaseModel):
    model: str
    """
    Resolved base model id the recommendation is sized for: the value you sent, or
    the automatically selected model when `model` was omitted. Pass it back as
    `model` on POST /autoscientist to launch against the same model.
    """

    hyperparams: Hyperparams
    """Hyperparameters derived for the resolved model and effective dataset size.

    POST /autoscientist applies the same values when `hyperparams` is omitted.
    Overriding is not advised.
    """
