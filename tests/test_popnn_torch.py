import torch
import popnn_torch


def test_forward_returns_logits_for_bce_with_logits_loss():
    """BCEWithLogitsLoss applies sigmoid internally; the model must return raw logits."""
    model = popnn_torch.Model(input_size=4, num_features=2, dropout=0)

    # Zero all weights and biases so the deterministic output is exactly 0.
    for p in model.parameters():
        p.data.fill_(0)

    x = torch.ones(1, 2, 4)
    out = model(x)

    expected = torch.zeros_like(out)
    assert torch.allclose(out, expected), f"expected raw logits 0, got {out}"

    # Guard against accidental reintroduction of F.logsigmoid in forward.
    logsigmoid_at_zero = torch.full_like(out, -0.6931)
