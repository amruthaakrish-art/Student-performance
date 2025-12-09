document.addEventListener('DOMContentLoaded', function() {
    feather.replace();
    
    initConfetti();
});

function completeQuest(questId) {
    fetch(`/complete-quest/${questId}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showXpPopup(data.xp);
            
            const questCard = document.querySelector(`[data-quest-id="${questId}"]`);
            if (questCard) {
                questCard.classList.add('completed');
                
                const completeBtn = questCard.querySelector('.complete-quest-btn');
                if (completeBtn) {
                    const completedBadge = document.createElement('span');
                    completedBadge.className = 'completed-badge';
                    completedBadge.innerHTML = '<i data-feather="check-circle"></i>';
                    completeBtn.replaceWith(completedBadge);
                    feather.replace();
                }
                
                const footer = questCard.querySelector('.quest-footer');
                if (footer) {
                    footer.innerHTML = '<div class="completed-status"><i data-feather="check-circle"></i><span>Completed!</span></div>';
                    feather.replace();
                }
            }
            
            triggerCelebration();
            
            updateXpDisplay(data.total_xp, data.level);
        }
    })
    .catch(error => {
        console.error('Error completing quest:', error);
    });
}

function showXpPopup(xp) {
    const popup = document.getElementById('xp-popup');
    const amountEl = document.getElementById('xp-amount');
    
    if (popup && amountEl) {
        amountEl.textContent = xp;
        popup.classList.remove('hidden');
        
        setTimeout(() => {
            popup.classList.add('hidden');
        }, 1500);
    }
}

function showAchievementUnlock(name, xp) {
    const overlay = document.getElementById('celebration-overlay');
    const nameEl = document.getElementById('achievement-name');
    const xpEl = document.getElementById('achievement-xp');
    
    if (overlay && nameEl && xpEl) {
        nameEl.textContent = name;
        xpEl.textContent = `+${xp} XP`;
        overlay.classList.remove('hidden');
        
        triggerConfetti();
        
        setTimeout(() => {
            overlay.classList.add('hidden');
        }, 3000);
    }
}

function updateXpDisplay(totalXp, level) {
    const xpStats = document.querySelectorAll('.quick-stats .stat span');
    xpStats.forEach(stat => {
        if (stat.textContent.includes('XP')) {
            stat.textContent = `${totalXp} XP`;
        }
    });
    
    const levelBadges = document.querySelectorAll('.level-badge span');
    levelBadges.forEach(badge => {
        if (badge.textContent.includes('Level')) {
            badge.textContent = `Level ${level}`;
        }
    });
}

let confetti = [];
let confettiCanvas = null;
let confettiCtx = null;

function initConfetti() {
    confettiCanvas = document.createElement('canvas');
    confettiCanvas.style.cssText = 'position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:10000;';
    confettiCanvas.width = window.innerWidth;
    confettiCanvas.height = window.innerHeight;
    document.body.appendChild(confettiCanvas);
    confettiCtx = confettiCanvas.getContext('2d');
    
    window.addEventListener('resize', () => {
        confettiCanvas.width = window.innerWidth;
        confettiCanvas.height = window.innerHeight;
    });
}

function triggerConfetti() {
    const colors = ['#00f0ff', '#a855f7', '#ff00aa', '#00ff88', '#ffcc00'];
    
    for (let i = 0; i < 100; i++) {
        confetti.push({
            x: Math.random() * confettiCanvas.width,
            y: -20,
            size: Math.random() * 10 + 5,
            color: colors[Math.floor(Math.random() * colors.length)],
            speed: Math.random() * 5 + 2,
            angle: Math.random() * Math.PI * 2,
            spin: (Math.random() - 0.5) * 0.2
        });
    }
    
    animateConfetti();
}

function animateConfetti() {
    if (confetti.length === 0) return;
    
    confettiCtx.clearRect(0, 0, confettiCanvas.width, confettiCanvas.height);
    
    confetti = confetti.filter(piece => {
        piece.y += piece.speed;
        piece.x += Math.sin(piece.angle) * 2;
        piece.angle += piece.spin;
        
        confettiCtx.fillStyle = piece.color;
        confettiCtx.beginPath();
        confettiCtx.arc(piece.x, piece.y, piece.size / 2, 0, Math.PI * 2);
        confettiCtx.fill();
        
        return piece.y < confettiCanvas.height + 20;
    });
    
    if (confetti.length > 0) {
        requestAnimationFrame(animateConfetti);
    } else {
        confettiCtx.clearRect(0, 0, confettiCanvas.width, confettiCanvas.height);
    }
}

function triggerCelebration() {
    const flash = document.createElement('div');
    flash.style.cssText = `
        position: fixed;
        inset: 0;
        background: linear-gradient(135deg, rgba(0, 240, 255, 0.2), rgba(168, 85, 247, 0.2));
        pointer-events: none;
        z-index: 9999;
        animation: flashAnim 0.3s ease-out forwards;
    `;
    
    const style = document.createElement('style');
    style.textContent = `
        @keyframes flashAnim {
            0% { opacity: 1; }
            100% { opacity: 0; }
        }
    `;
    document.head.appendChild(style);
    document.body.appendChild(flash);
    
    setTimeout(() => {
        flash.remove();
        style.remove();
    }, 300);
}

document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('mouseenter', function() {
        const icon = this.querySelector('svg');
        if (icon) {
            icon.style.transform = 'translateX(5px)';
            icon.style.transition = 'transform 0.2s ease';
        }
    });
    
    item.addEventListener('mouseleave', function() {
        const icon = this.querySelector('svg');
        if (icon) {
            icon.style.transform = 'translateX(0)';
        }
    });
});

document.querySelectorAll('.btn').forEach(btn => {
    btn.addEventListener('mousedown', function() {
        this.style.transform = 'scale(0.98)';
    });
    
    btn.addEventListener('mouseup', function() {
        this.style.transform = '';
    });
    
    btn.addEventListener('mouseleave', function() {
        this.style.transform = '';
    });
});

const easterEggCode = ['ArrowUp', 'ArrowUp', 'ArrowDown', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'ArrowLeft', 'ArrowRight', 'b', 'a'];
let easterEggIndex = 0;

document.addEventListener('keydown', function(e) {
    if (e.key === easterEggCode[easterEggIndex]) {
        easterEggIndex++;
        
        if (easterEggIndex === easterEggCode.length) {
            triggerEasterEgg();
            easterEggIndex = 0;
        }
    } else {
        easterEggIndex = 0;
    }
});

function triggerEasterEgg() {
    triggerConfetti();
    
    const rocket = document.createElement('div');
    rocket.innerHTML = '🚀';
    rocket.style.cssText = `
        position: fixed;
        bottom: -50px;
        left: 50%;
        font-size: 50px;
        z-index: 10001;
        animation: rocketLaunch 2s ease-in forwards;
    `;
    
    const style = document.createElement('style');
    style.textContent = `
        @keyframes rocketLaunch {
            0% { 
                transform: translateX(-50%) translateY(0) rotate(0deg);
            }
            100% { 
                transform: translateX(-50%) translateY(-150vh) rotate(10deg);
            }
        }
    `;
    document.head.appendChild(style);
    document.body.appendChild(rocket);
    
    setTimeout(() => {
        rocket.remove();
        style.remove();
    }, 2000);
}

if (document.querySelector('.xp-bar')) {
    setTimeout(() => {
        document.querySelectorAll('.xp-bar').forEach(bar => {
            bar.style.transition = 'width 1s ease-out';
        });
    }, 100);
}

if (document.querySelector('.circle-progress')) {
    setTimeout(() => {
        document.querySelectorAll('.circle-progress').forEach(circle => {
            circle.style.animation = 'progress 1.5s ease-out forwards';
        });
    }, 500);
}
