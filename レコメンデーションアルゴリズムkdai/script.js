async function fetchNews() {
    const category = document.getElementById('category-select').value;
    const container = document.getElementById('news-container');
    const loading = document.getElementById('loading');

    if (!category) return;

    // 表示の初期化
    container.innerHTML = '';
    loading.style.display = 'block';

    try {
        // バックエンドへリクエスト
        const response = await fetch(`/api/news/${category}`);
        const data = await response.json();

        // ニュースデータ表示
        data.forEach(item => {
            const div = document.createElement('div');
            div.className = 'news-item';
            div.innerHTML = `
                <h3><a href="${item.link}" target="_blank">${item.title}</a></h3>
                <span class="tag"># ${item.tag}</span>
            `;
            container.appendChild(div);
        });
    } catch (error) {
        console.error("エラーが発生しました:", error);
    } finally {
        loading.style.display = 'none';
    }
}