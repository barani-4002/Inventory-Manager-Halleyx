document.addEventListener('DOMContentLoaded', () => {
    const API_BASE_URL = 'http://127.0.0.1:8000';
    const productForm = document.getElementById('product-form');
    const productTableBody = document.getElementById('product-table').querySelector('tbody');

    const fetchProducts = async () => {
        try {
            const response = await fetch(`${API_BASE_URL}/products`);
            if (!response.ok) throw new Error('Failed to fetch products.');
            const products = await response.json();
            renderProducts(products);
        } catch (error) {
            console.error('Error fetching products:', error);
        }
    };

    const renderProducts = (products) => {
        productTableBody.innerHTML = '';
        products.forEach(product => {
            const row = productTableBody.insertRow();
            row.innerHTML = `
                <td>${product.id}</td>
                <td>${product.name}</td>
                <td>${product.category}</td>
                <td>₹${product.price.toFixed(2)}</td>
                <td>${product.stock}</td>
                <td class="actions">
                    <button class="edit" onclick="editProduct(${product.id})">Edit</button>
                    <button class="delete" onclick="deleteProduct(${product.id})">Delete</button>
                </td>
            `;
        });
    };

    const createProduct = async (event) => {
        event.preventDefault();
        const name = document.getElementById('name').value;
        const category = document.getElementById('category').value;
        const price = parseFloat(document.getElementById('price').value);
        const stock = parseInt(document.getElementById('stock').value);

        try {
            const response = await fetch(`${API_BASE_URL}/products`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, category, price, stock })
            });

            if (!response.ok) {
                const error = await response.json();
                alert(`Error creating product: ${JSON.stringify(error.detail)}`);
                return;
            }

            productForm.reset();
            fetchProducts();
        } catch (error) {
            console.error('Error creating product:', error);
        }
    };

    window.deleteProduct = async (id) => {
        if (!confirm(`Are you sure you want to delete product with ID ${id}?`)) {
            return;
        }

        try {
            const response = await fetch(`${API_BASE_URL}/products/${id}`, {
                method: 'DELETE'
            });

            if (!response.ok) {
                const error = await response.json();
                alert(`Error deleting product: ${JSON.stringify(error.detail)}`);
                return;
            }

            fetchProducts();
        } catch (error) {
            console.error('Error deleting product:', error);
        }
    };

    window.editProduct = (id) => {
        alert(`Edit functionality for product ID ${id} `);
    };

    productForm.addEventListener('submit', createProduct);
    fetchProducts();
});