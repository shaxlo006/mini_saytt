const imageInput = document.querySelector('#image');
const imagePreview = document.querySelector('#image-preview');

if (imageInput && imagePreview) {
    imageInput.addEventListener('change', () => {
        const file = imageInput.files[0];

        if (!file) {
            imagePreview.innerHTML = '<span>Rasm oldindan ko\'rinishi</span>';
            return;
        }

        const reader = new FileReader();
        reader.onload = (event) => {
            imagePreview.innerHTML = '';

            const image = document.createElement('img');
            image.src = event.target.result;
            image.alt = 'Tanlangan mahsulot rasmi';
            imagePreview.appendChild(image);
        };
        reader.readAsDataURL(file);
    });
}
