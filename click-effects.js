// 点击效果脚本
const clickEffects = {
    // 爱心和表情包数组
    items: [
        '❤️', '💖', '💗', '💓', '💘', '💙', '💚', '💛', '💜',
        '😀', '😃', '😄', '😁', '😆', '😅', '😊', '😇', '🙂',
        '🙃', '😉', '😌', '😍', '🥰', '😘', '😗', '😙', '😚'
    ],
    
    // 初始化点击效果
    init: function() {
        document.addEventListener('click', this.createEffect.bind(this));
    },
    
    // 创建点击效果
    createEffect: function(e) {
        const item = document.createElement('div');
        item.className = 'click-effect';
        item.textContent = this.items[Math.floor(Math.random() * this.items.length)];
        
        // 设置位置
        item.style.left = e.clientX + 'px';
        item.style.top = e.clientY + 'px';
        
        // 添加到页面
        document.body.appendChild(item);
        
        // 动画效果
        item.style.animation = 'clickEffect 1s ease-out forwards';
        
        // 动画结束后移除元素
        setTimeout(() => {
            item.remove();
        }, 1000);
    }
};

// 页面加载完成后初始化
window.addEventListener('load', function() {
    clickEffects.init();
});
