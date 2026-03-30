import torch
import torch.optim as optim
from core.image_utils import load_image, tensor_to_image, device
from core.model import build_model

def run_style_transfer(
    content_input,
    style_input,
    num_steps=300,
    style_weight=1_000_000,
    content_weight=1,
    progress_callback=None,
):
    content_img = load_image(content_input)
    style_img   = load_image(style_input)
    model, style_losses, content_losses = build_model(content_img, style_img, device)
    input_img = content_img.clone().requires_grad_(True)
    optimizer = optim.LBFGS([input_img])
    step = [0]

    while step[0] < num_steps:
        def closure():
            with torch.no_grad():
                input_img.clamp_(0, 1)
            optimizer.zero_grad()
            model(input_img)
            loss = style_weight * sum(s.loss for s in style_losses) + \
                   content_weight * sum(c.loss for c in content_losses)
            loss.backward()
            step[0] += 1
            if progress_callback and step[0] % 10 == 0:
                progress_callback(step[0], num_steps)
            return loss
        optimizer.step(closure)

    with torch.no_grad():
        input_img.clamp_(0, 1)
    return tensor_to_image(input_img)