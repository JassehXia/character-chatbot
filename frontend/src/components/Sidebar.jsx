import React from 'react';
import '../styles/Sidebar.css';

const Sidebar = ({ selectedCharacter, onSelectCharacter }) => {
    const characters = [
        'Spencer Reid',
        'Choso',
        'Tim Hicks',
        'Brutus Buckeye',
        'Purdue Pete'
    ];

    const handleSignIn = () => {
        window.location.href = "http://localhost:8000/api/auth/login";
    };


    return (
        <div className="sidebar">
            {/* Sign In button at the top */}
            <button className="sign-in-button" onClick={handleSignIn}>
                Sign In
            </button>

            <h3 className="sidebar-title">Characters</h3>
            <ul className="character-list">
                {characters.map((char) => (
                    <li
                        key={char}
                        className={`character-item ${selectedCharacter === char ? 'active' : ''}`}
                        onClick={() => onSelectCharacter(char)}
                    >
                        {char}
                    </li>
                ))}
            </ul>
        </div>
    );
};

export default Sidebar;
