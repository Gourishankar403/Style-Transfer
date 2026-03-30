import torch.nn as nn
import torchvision.models as models
from core.losses import ContentLoss, StyleLoss, Normalization

CONTENT_LAYERS = ["conv_4"]
STYLE_LAYERS   = ["conv_1", "conv_2", "conv_3", "conv_4", "conv_5"]

def build_model(content_img, style_img, device):
    vgg = models.vgg19(weights=models.VGG19_Weights.DEFAULT).features.to(device).eval()
    model = nn.Sequential(Normalization(device))
    content_losses, style_losses = [], []
    i = 0

    for layer in vgg.children():
        if isinstance(layer, nn.Conv2d):
            i += 1
            name = f"conv_{i}"
        elif isinstance(layer, nn.ReLU):
            name = f"relu_{i}"
            layer = nn.ReLU(inplace=False)
        elif isinstance(layer, nn.MaxPool2d):
            name = f"pool_{i}"
        elif isinstance(layer, nn.BatchNorm2d):
            name = f"bn_{i}"
        else:
            name = f"other_{i}"

        model.add_module(name, layer)

        if name in CONTENT_LAYERS:
            cl = ContentLoss(model(content_img).detach())
            model.add_module(f"content_loss_{i}", cl)
            content_losses.append(cl)

        if name in STYLE_LAYERS:
            sl = StyleLoss(model(style_img).detach())
            model.add_module(f"style_loss_{i}", sl)
            style_losses.append(sl)

    for j in range(len(model) - 1, -1, -1):
        if isinstance(model[j], (ContentLoss, StyleLoss)):
            break
    return model[:j+1], style_losses, content_losses