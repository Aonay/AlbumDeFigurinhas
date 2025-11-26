from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from .forms import CustomUserCreationForm
import random

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('album')
    else:
        form = CustomUserCreationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def album_view(request):
    # Generate 12 random stickers
    stickers = []
    for i in range(1, 13):
        # Randomize between kitten and picsum for variety
        if random.choice([True, False]):
            img_url = f"https://placekitten.com/200/200?image={random.randint(1, 16)}"
        else:
            img_url = f"https://picsum.photos/200?random={random.randint(1, 1000)}"
            
        stickers.append({
            'id': i,
            'name': f'Figurinha #{random.randint(100, 999)}',
            'number': random.randint(1, 500),
            'image': img_url
        })
    
    return render(request, 'album.html', {'stickers': stickers})
