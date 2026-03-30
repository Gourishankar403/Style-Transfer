import torch
import torchvision.transforms as transforms
from PIL import Image

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
IMG_SIZE = 512

def load_image(image_input, size=IMG_SIZE):
    img = image_input.convert("RGB") if not isinstance(image_input, str) else Image.open(image_input).convert("RGB")
    t = transforms.Compose([transforms.Resize((size, size)), transforms.ToTensor()])
    return t(img).unsqueeze(0).to(device)

def tensor_to_image(tensor):
    img = tensor.squeeze(0).detach().cpu().clamp(0, 1)
    return transforms.ToPILImage()(img)