document.addEventListener('DOMContentLoaded', () => {
    const loginBox = document.querySelector('.login-box');
    const form = document.querySelector('form');
    const inputs = document.querySelectorAll('input');

    // 1. Анимация появления при загрузке
    loginBox.style.opacity = '0';
    loginBox.style.transform = 'translateY(20px)';
    
    setTimeout(() => {
        loginBox.style.transition = 'all 0.6s ease-out';
        loginBox.style.opacity = '1';
        loginBox.style.transform = 'translateY(0)';
    }, 100);

    // 2. Эффект "тряски" при пустом поле (симуляция ошибки)
    form.addEventListener('submit', (e) => {
        let hasError = false;
        
        inputs.forEach(input => {
            if (input.value.trim() === '') {
                hasError = true;
                input.style.borderColor = '#ff4d4d';
            }
        });

        if (hasError) {
            e.preventDefault(); // Не отправляем форму
            loginBox.classList.add('shake');
            setTimeout(() => {
                loginBox.classList.remove('shake');
            }, 500);
        }
    });

    // Очистка красной рамки при печати
    inputs.forEach(input => {
        input.addEventListener('input', () => {
            input.style.borderColor = '#ddd';
        });
    });
});
document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('bookSearch');
    const cards = document.querySelectorAll('.book-card');

    // Живой поиск
    searchInput.addEventListener('input', (e) => {
        const value = e.target.value.toLowerCase();
        
        cards.forEach(card => {
            const title = card.querySelector('h3').textContent.toLowerCase();
            const author = card.querySelector('p').textContent.toLowerCase();
            
            if (title.includes(value) || author.includes(value)) {
                card.style.display = 'block';
                card.style.animation = 'fadeIn 0.5s';
            } else {
                card.style.display = 'none';
            }
        });
    });
});

// Функция выхода
document.addEventListener('DOMContentLoaded', () => {
    const logoutBtn = document.querySelector('.logout-btn');
    
    if (logoutBtn) {
        logoutBtn.addEventListener('click', () => {
            if (confirm('Вы уверены, что хотите выйти?')) {
                // Очищаем данные сеанса
                localStorage.removeItem('userSession');
                sessionStorage.clear();
                
                // Перенаправляем на страницу входа
                window.location.href = 'index.html';
            }
        });
    }
});