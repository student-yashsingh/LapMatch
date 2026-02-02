document.addEventListener('DOMContentLoaded', () => {
    // Fetch laptops from the backend and populate the table
    const fetchLaptopsBtn = document.getElementById('fetchLaptopsBtn');
    const laptopTableBody = document.getElementById('laptopTableBody');

    fetchLaptopsBtn.addEventListener('click', async () => {
        try {
            const response = await fetch('/api/laptops');
            const laptops = await response.json();

            laptopTableBody.innerHTML = '';

            // Populate the table with fetched laptop data
            laptops.forEach(laptop => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${laptop.model}</td>
                    <td>${laptop.processor}</td>
                    <td>${laptop.ram}</td>
                    <td>${laptop.storage}</td>
                    <td>${laptop.price}</td>
                `;
                laptopTableBody.appendChild(row);
            });
        } catch (error) {
            console.error('Error fetching laptops:', error);
        }
    });

    // Handle login form submission
    const loginForm = document.getElementById('loginForm');
    loginForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        try {
            const response = await fetch('/api/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            const result = await response.json();
            alert(result.message);
        } catch (error) {
            console.error('Error logging in:', error);
        }
    });

    // Handle signup form submission
    const signupForm = document.getElementById('signupForm');
    signupForm.addEventListener('submit', async (event) => {
        event.preventDefault();

        const username = document.getElementById('signupUsername').value;
        const password = document.getElementById('signupPassword').value;

        try {
            const response = await fetch('/api/signup', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, password })
            });
            const result = await response.json();
            alert(result.message);
        } catch (error) {
            console.error('Error signing up:', error);
        }
    });
});
