// GitHub Pages ishlatilsa, haqiqiy HTTPS backend manzilini yozing.
// Render serverida avtomatik ishlaydi. Tokenni bu yerga yozmang.
window.FAYOZ_API_URL = location.hostname.endsWith('github.io') ? '' : location.origin;
