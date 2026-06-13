/**
 * ERUZEM Atatürk İlkeleri ve İnkılap Tarihi II Sınav Hazırlık Platformu
 * Application Controller
 */

document.addEventListener("DOMContentLoaded", () => {
    // ==========================================================================
    // STATE VARIABLES
    // ==========================================================================
    let currentQuestions = [];
    let currentQuestionIndex = 0;
    let userAnswers = [];
    let startTime = null;
    let timerInterval = null;
    
    // Persistent Stats (loaded from localStorage)
    let wrongQuestions = JSON.parse(localStorage.getItem("eruzem_wrong_questions")) || [];
    let highScore = parseFloat(localStorage.getItem("eruzem_high_score")) || 0;
    let completedRuns = parseInt(localStorage.getItem("eruzem_completed_runs")) || 0;

    // ==========================================================================
    // DOM ELEMENTS
    // ==========================================================================
    // Screens/Sections
    const homeScreen = document.getElementById("home-screen");
    const quizScreen = document.getElementById("quiz-screen");
    const resultsScreen = document.getElementById("results-screen");

    // Buttons & Toggles
    const themeToggleBtn = document.getElementById("theme-toggle-btn");
    const modePracticeBtn = document.getElementById("mode-practice-btn");
    const modeMarathonBtn = document.getElementById("mode-marathon-btn");
    const modeReviewBtn = document.getElementById("mode-review-btn");
    const nextQuestionBtn = document.getElementById("next-question-btn");
    const quitQuizBtn = document.getElementById("quit-quiz-btn");
    const retryQuizBtn = document.getElementById("retry-quiz-btn");
    const goHomeBtn = document.getElementById("go-home-btn");

    // Displays (Home Screen)
    const statHighScore = document.getElementById("stat-high-score");
    const statCompletedRuns = document.getElementById("stat-completed-runs");
    const statWrongCount = document.getElementById("stat-wrong-count");
    const wrongBadge = document.getElementById("wrong-badge");
    const categoriesContainer = document.getElementById("categories-container");

    // Displays (Quiz Screen)
    const quizCategoryBadge = document.getElementById("quiz-category-badge");
    const quizProgressText = document.getElementById("quiz-progress-text");
    const quizProgressBar = document.getElementById("quiz-progress-bar");
    const questionDisplayText = document.getElementById("question-display-text");
    const optionsDisplayList = document.getElementById("options-display-list");
    const explanationContainer = document.getElementById("explanation-container");
    const explanationDisplayText = document.getElementById("explanation-display-text");

    // Displays (Results Screen)
    const resultsRingProgress = document.getElementById("results-ring-progress");
    const resultsPercent = document.getElementById("results-percent");
    const resultsScoreFraction = document.getElementById("results-score-fraction");
    const resultsCorrectCount = document.getElementById("results-correct-count");
    const resultsIncorrectCount = document.getElementById("results-incorrect-count");
    const resultsDuration = document.getElementById("results-duration");
    const reviewQuestionsContainer = document.getElementById("review-questions-container");
    const resultsReviewPanel = document.getElementById("results-review-panel");

    // Sounds
    const audioCorrect = document.getElementById("audio-correct");
    const audioIncorrect = document.getElementById("audio-incorrect");

    // ==========================================================================
    // INITIALIZATION & SETUP
    // ==========================================================================
    function init() {
        setupTheme();
        loadLocalStats();
        renderCategories();
        setupEventListeners();
        setupKeyboardSupport();
    }

    // Load stats and update UI
    function loadLocalStats() {
        statHighScore.textContent = `${highScore.toFixed(0)}%`;
        statCompletedRuns.textContent = completedRuns;
        statWrongCount.textContent = wrongQuestions.length;
        wrongBadge.textContent = wrongQuestions.length;

        // Enable/Disable review mode button depending on if there are wrong questions
        if (wrongQuestions.length > 0) {
            modeReviewBtn.removeAttribute("disabled");
        } else {
            modeReviewBtn.setAttribute("disabled", "true");
        }
    }

    // Set up themes (dark mode default)
    function setupTheme() {
        const savedTheme = localStorage.getItem("eruzem_theme") || "dark";
        if (savedTheme === "light") {
            document.body.classList.remove("dark-mode");
            document.body.classList.add("light-mode");
        } else {
            document.body.classList.add("dark-mode");
            document.body.classList.remove("light-mode");
        }
    }

    // Toggle theme
    themeToggleBtn.addEventListener("click", () => {
        if (document.body.classList.contains("dark-mode")) {
            document.body.classList.remove("dark-mode");
            document.body.classList.add("light-mode");
            localStorage.setItem("eruzem_theme", "light");
        } else {
            document.body.classList.add("dark-mode");
            document.body.classList.remove("light-mode");
            localStorage.setItem("eruzem_theme", "dark");
        }
    });

    // Render category cards dynamically
    function renderCategories() {
        // Find unique categories and count questions
        const categoriesMap = {};
        QUESTIONS.forEach(q => {
            if (!categoriesMap[q.category]) {
                categoriesMap[q.category] = 0;
            }
            categoriesMap[q.category]++;
        });

        // Group into array
        const categories = Object.keys(categoriesMap).map((name, index) => {
            return {
                id: index + 1,
                name: name,
                count: categoriesMap[name]
            };
        });

        // Clear container
        categoriesContainer.innerHTML = "";

        // Build HTML
        categories.forEach(cat => {
            const card = document.createElement("button");
            card.className = "category-card";
            card.innerHTML = `
                <div class="category-card-header">
                    <span class="category-num">Slayt ${cat.id}</span>
                    <span class="category-qcount">${cat.count} Soru</span>
                </div>
                <h3>${cat.name}</h3>
                <div class="category-card-footer">
                    Konuyu Çalış <i class="fa-solid fa-arrow-right"></i>
                </div>
            `;
            
            card.addEventListener("click", () => {
                const selected = QUESTIONS.filter(q => q.category === cat.name);
                // Shuffle questions within category for better learning
                const shuffled = shuffleArray([...selected]);
                startQuiz(shuffled, cat.name);
            });

            categoriesContainer.appendChild(card);
        });
    }

    // Helper: Shuffle Array (Fisher-Yates)
    function shuffleArray(array) {
        for (let i = array.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [array[i], array[j]] = [array[j], array[i]];
        }
        return array;
    }

    // Helper: Screen view switcher with animations
    function switchScreen(activeSection) {
        const sections = [homeScreen, quizScreen, resultsScreen];
        sections.forEach(sec => {
            if (sec === activeSection) {
                sec.style.display = "block";
                setTimeout(() => sec.classList.add("active"), 50);
            } else {
                sec.classList.remove("active");
                sec.style.display = "none";
            }
        });
    }

    // ==========================================================================
    // EVENT LISTENERS
    // ==========================================================================
    function setupEventListeners() {
        // Mode: Quick Practice
        modePracticeBtn.addEventListener("click", () => {
            const shuffledAll = shuffleArray([...QUESTIONS]);
            const selected = shuffledAll.slice(0, 20);
            startQuiz(selected, "Pratik Yap (20 Soru)");
        });

        // Mode: Marathon (All 100 questions)
        modeMarathonBtn.addEventListener("click", () => {
            const shuffledAll = shuffleArray([...QUESTIONS]);
            startQuiz(shuffledAll, "Maraton (100 Soru)");
        });

        // Mode: Review wrong questions
        modeReviewBtn.addEventListener("click", () => {
            if (wrongQuestions.length === 0) return;
            const selected = QUESTIONS.filter(q => wrongQuestions.includes(q.id));
            const shuffled = shuffleArray([...selected]);
            startQuiz(shuffled, "Yanlışları Tekrar Çöz");
        });

        // Quiz navigation: Next Question
        nextQuestionBtn.addEventListener("click", () => {
            nextQuestion();
        });

        // Quiz navigation: Exit quiz
        quitQuizBtn.addEventListener("click", () => {
            if (confirm("Sınavdan çıkmak istediğinize emin misiniz? İlerlemeniz kaydedilmeyecektir.")) {
                stopTimer();
                switchScreen(homeScreen);
            }
        });

        // Results screen: Retry Quiz
        retryQuizBtn.addEventListener("click", () => {
            const originalQuestions = [...currentQuestions];
            // Reshuffle for retrying
            const reshuffled = shuffleArray(originalQuestions);
            startQuiz(reshuffled, quizCategoryBadge.textContent);
        });

        // Results screen: Back to home
        goHomeBtn.addEventListener("click", () => {
            switchScreen(homeScreen);
        });
    }

    // Keyboard controls for keyboard users
    function setupKeyboardSupport() {
        document.addEventListener("keydown", (e) => {
            // Only capture keyboard if the quiz screen is active
            if (!quizScreen.classList.contains("active")) return;

            const key = e.key.toUpperCase();

            // Answer selection (A, B, C, D)
            const optionKeys = ["A", "B", "C", "D"];
            if (optionKeys.includes(key)) {
                const keyIndex = optionKeys.indexOf(key);
                const buttons = optionsDisplayList.querySelectorAll(".option-btn");
                if (buttons && buttons[keyIndex] && !buttons[keyIndex].disabled) {
                    buttons[keyIndex].click();
                }
            }

            // Next Question (Space / Enter)
            if ((e.key === " " || e.key === "Enter") && !nextQuestionBtn.disabled) {
                e.preventDefault(); // Prevent page scroll on space
                nextQuestionBtn.click();
            }
        });
    }

    // ==========================================================================
    // QUIZ GAME ENGINE
    // ==========================================================================
    function startQuiz(questionsList, modeTitle) {
        currentQuestions = questionsList;
        currentQuestionIndex = 0;
        userAnswers = [];
        startTime = Date.now();
        
        quizCategoryBadge.textContent = modeTitle;
        switchScreen(quizScreen);
        displayQuestion(0);
        startTimer();
    }

    function displayQuestion(index) {
        // Reset option display state
        optionsDisplayList.innerHTML = "";
        explanationContainer.style.display = "none";
        nextQuestionBtn.setAttribute("disabled", "true");
        nextQuestionBtn.innerHTML = index === currentQuestions.length - 1 ? 
            'Sınavı Bitir <i class="fa-solid fa-flag-checkered"></i>' : 
            'Sonraki Soru <i class="fa-solid fa-arrow-right"></i>';

        const q = currentQuestions[index];

        // Progress details
        quizProgressText.textContent = `Soru ${index + 1}/${currentQuestions.length}`;
        const progressPercent = ((index) / currentQuestions.length) * 100;
        quizProgressBar.style.width = `${progressPercent}%`;

        // Render question text
        questionDisplayText.textContent = q.question;

        // Render option buttons
        const optionMarkers = ["A", "B", "C", "D"];
        q.options.forEach((opt, oIdx) => {
            const btn = document.createElement("button");
            btn.className = "option-btn";
            btn.innerHTML = `
                <span class="option-marker">${optionMarkers[oIdx]}</span>
                <span class="option-label">${opt}</span>
            `;
            btn.addEventListener("click", () => handleOptionClick(btn, oIdx, q.answer, q));
            optionsDisplayList.appendChild(btn);
        });
    }

    function handleOptionClick(selectedBtn, selectedIndex, correctIndex, questionObj) {
        const allOptionBtns = optionsDisplayList.querySelectorAll(".option-btn");
        
        // Disable all options immediately to freeze input
        allOptionBtns.forEach(btn => btn.disabled = true);

        const isCorrect = selectedIndex === correctIndex;

        // Feedback styling and sounds
        if (isCorrect) {
            selectedBtn.classList.add("correct");
            selectedBtn.classList.add("pulse-correct-animation");
            playSound(audioCorrect);
            
            // Remove from wrong pool if answered correctly
            const indexInWrong = wrongQuestions.indexOf(questionObj.id);
            if (indexInWrong > -1) {
                wrongQuestions.splice(indexInWrong, 1);
                localStorage.setItem("eruzem_wrong_questions", JSON.stringify(wrongQuestions));
            }
        } else {
            selectedBtn.classList.add("incorrect");
            selectedBtn.classList.add("shake-animation");
            
            // Highlight correct answer
            allOptionBtns[correctIndex].classList.add("correct");
            playSound(audioIncorrect);

            // Add to wrong pool if not already there
            if (!wrongQuestions.includes(questionObj.id)) {
                wrongQuestions.push(questionObj.id);
                localStorage.setItem("eruzem_wrong_questions", JSON.stringify(wrongQuestions));
            }
        }

        // Record user answer
        userAnswers.push({
            questionId: questionObj.id,
            selectedIndex: selectedIndex,
            correctIndex: correctIndex,
            isCorrect: isCorrect,
            questionObj: questionObj
        });

        // Show Explanation Box
        explanationDisplayText.textContent = questionObj.explanation;
        explanationContainer.style.display = "block";

        // Enable next button
        nextQuestionBtn.removeAttribute("disabled");
        // Scroll to explanation box for visibility on small screens
        setTimeout(() => {
            explanationContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }, 100);
    }

    function playSound(audioEl) {
        if (!audioEl) return;
        try {
            audioEl.currentTime = 0;
            audioEl.play().catch(err => {
                // Ignore autoplay/user-interaction blocking errors gracefully
                console.log("Audio play blocked: " + err);
            });
        } catch(e) {
            console.error("Audio error: ", e);
        }
    }

    function nextQuestion() {
        currentQuestionIndex++;
        if (currentQuestionIndex < currentQuestions.length) {
            // Update progress bar to include current question being loaded
            const progressPercent = (currentQuestionIndex / currentQuestions.length) * 100;
            quizProgressBar.style.width = `${progressPercent}%`;
            displayQuestion(currentQuestionIndex);
        } else {
            quizProgressBar.style.width = `100%`;
            stopTimer();
            finishQuiz();
        }
    }

    // ==========================================================================
    // TIMER UTILITIES
    // ==========================================================================
    function startTimer() {
        // We calculate duration dynamically on finish, but we can log progress if needed
    }

    function stopTimer() {
        // Stops any timer logs
    }

    function formatTime(ms) {
        const totalSecs = Math.floor(ms / 1000);
        const mins = Math.floor(totalSecs / 60);
        const secs = totalSecs % 60;
        return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    }

    // ==========================================================================
    // FINISH & RESULTS DISPLAY
    // ==========================================================================
    function finishQuiz() {
        const durationMs = Date.now() - startTime;
        const correctCount = userAnswers.filter(a => a.isCorrect).length;
        const incorrectCount = currentQuestions.length - correctCount;
        const percent = (correctCount / currentQuestions.length) * 100;

        // Save progress to stats
        completedRuns++;
        localStorage.setItem("eruzem_completed_runs", completedRuns.toString());

        if (percent > highScore) {
            highScore = percent;
            localStorage.setItem("eruzem_high_score", highScore.toString());
        }

        // Reload the home screen stats
        loadLocalStats();

        // Populate Results UI
        resultsPercent.textContent = `${percent.toFixed(0)}%`;
        resultsScoreFraction.textContent = `${correctCount}/${currentQuestions.length} Doğru`;
        resultsCorrectCount.textContent = correctCount;
        resultsIncorrectCount.textContent = incorrectCount;
        resultsDuration.textContent = formatTime(durationMs);

        // Circular progress ring animation
        // dashoffset = dasharray - (percent/100) * dasharray
        const ringDashArray = 439.82; // 2 * PI * r (r=70)
        const offset = ringDashArray - (percent / 100) * ringDashArray;
        resultsRingProgress.style.strokeDashoffset = offset;

        // Set color of progress ring based on score
        if (percent >= 70) {
            resultsRingProgress.style.stroke = "var(--correct-color)";
        } else if (percent >= 50) {
            resultsRingProgress.style.stroke = "var(--warning-color)";
        } else {
            resultsRingProgress.style.stroke = "var(--incorrect-color)";
        }

        // Render incorrect answers review panel
        const failedAnswers = userAnswers.filter(a => !a.isCorrect);
        reviewQuestionsContainer.innerHTML = "";

        if (failedAnswers.length > 0) {
            resultsReviewPanel.style.display = "block";
            
            const optionMarkers = ["A", "B", "C", "D"];
            failedAnswers.forEach((ans, idx) => {
                const item = document.createElement("div");
                item.className = "review-item";
                item.innerHTML = `
                    <div class="review-item-header">
                        <span class="review-category">${ans.questionObj.category}</span>
                        <span class="category-num">Soru ID: #${ans.questionObj.id}</span>
                    </div>
                    <p class="review-question">${ans.questionObj.question}</p>
                    <div class="review-answers">
                        <div class="review-ans-box user-choice">
                            <i class="fa-solid fa-xmark"></i>
                            <strong>Senin Şıkkın:</strong> ${optionMarkers[ans.selectedIndex]}) ${ans.questionObj.options[ans.selectedIndex]}
                        </div>
                        <div class="review-ans-box correct-choice">
                            <i class="fa-solid fa-check"></i>
                            <strong>Doğru Şık:</strong> ${optionMarkers[ans.correctIndex]}) ${ans.questionObj.options[ans.correctIndex]}
                        </div>
                    </div>
                    <p class="review-explanation">
                        <strong>Açıklama:</strong> ${ans.questionObj.explanation}
                    </p>
                `;
                reviewQuestionsContainer.appendChild(item);
            });
        } else {
            // Hide the panel if there are no errors (perfect score!)
            resultsReviewPanel.style.display = "none";
        }

        switchScreen(resultsScreen);
    }

    // Run Initializer
    init();
});
