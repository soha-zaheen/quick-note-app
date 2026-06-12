async function loadNotes() {
    const response = await fetch('/notes');
    const notes = await response.json();

    const notesList = document.getElementById('notesList');
    notesList.innerHTML = '';

    notes.forEach(note => {
        const div = document.createElement('div');
        div.className = 'note';
        div.textContent = note.content;

        notesList.appendChild(div);
    });
}

async function saveNote() {
    const noteInput = document.getElementById('noteInput');
    const content = noteInput.value.trim();

    if (!content) {
        alert('Please enter a note');
        return;
    }

    await fetch('/notes', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ content })
    });

    noteInput.value = '';

    loadNotes();
}

window.onload = loadNotes;