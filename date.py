# CSS for the date invitation
CSS = r"""
/* 1. Imports the ultra-bubbly 'Fredoka' font from Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600&display=swap');

body {
    font-family: 'Fredoka', sans-serif;
    background-color: #FFC0CB; /* Beautiful Baby Pink */
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    margin: 0;
}

.container {
    text-align: center;
    padding: 30px;
    background-color: rgba(255, 255, 255, 0.5); /* Soft glass effect */
    border-radius: 30px; /* Extra rounded, bubbly corners */
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.05);
    backdrop-filter: blur(5px);
    border: 2px solid rgba(255, 255, 255, 0.5);
    max-width: 90%;
}

h1 {
    color: #ff4d6d; /* Soft, cute berry-pink color */
    font-weight: 600;
    font-size: 2.8rem;
    margin-bottom: 25px;
    text-shadow: 2px 2px 0px #ffffff; 
}

p {
    font-family: 'Fredoka', sans-serif;
    font-weight: 400;
    font-size: 1.4rem;
    color: #ff758f;
    text-shadow: 1px 1px 0px #ffffff;
}

button {
    font-family: 'Fredoka', sans-serif;
    font-weight: 600;
    font-size: 1.5rem;
    padding: 14px 35px;
    margin: 12px;
    border: none;
    border-radius: 50px; /* Bubbly pill shape */
    cursor: pointer;
    transition: transform 0.1s ease, box-shadow 0.1s ease;
    box-shadow: 0 6px 15px rgba(0, 0, 0, 0.1);
}

button:active {
    transform: scale(0.92);
}

/* Back to the classic Green for YES */
#yesBtn {
    background-color: #2ecc71; 
    color: white;
}

/* Back to the classic Red for NO */
#noBtn {
    background-color: #e74c3c; 
    color: white;
    position: absolute; /* Crucial for the escaping movement */
}

/* Weekday choices layout */
.weekdays {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    max-width: 450px;
    margin: 15px auto 0 auto;
}

/* Bubbly style for the day options */
.day-btn {
    background-color: #ffffff;
    color: #ff4d6d;
    border: 3px solid #ffb3c1;
    font-size: 1.2rem;
    padding: 10px 22px;
    margin: 6px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}

.day-btn:hover {
    background-color: #ffb3c1;
    color: white;
}
"""