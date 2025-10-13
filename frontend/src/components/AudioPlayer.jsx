import React, { useState, useRef } from 'react';

const AudioPlayer = () => {
  const [isPlaying, setIsPlaying] = useState(false);
  const [isLoading, setIsLoading] = useState(true);
  const [hasError, setHasError] = useState(false);
  const audioRef = useRef(null);

  const handlePlayPause = async () => {
    if (audioRef.current) {
      try {
        if (isPlaying) {
          audioRef.current.pause();
          setIsPlaying(false);
        } else {
          await audioRef.current.play();
          setIsPlaying(true);
        }
      } catch (error) {
        console.error('Error playing audio:', error);
        alert('Error playing audio. Please check if the file exists.');
      }
    }
  };

  const handleEnded = () => {
    setIsPlaying(false);
  };

  const handleLoadedMetadata = () => {
    setIsLoading(false);
  };

  const handleError = (e) => {
    console.error('Audio error:', e);
    setHasError(true);
    setIsLoading(false);
    alert('Error loading audio file. Please check if the file exists and is accessible.');
  };

  const handleCanPlay = () => {
    console.log('Audio can play');
    setIsLoading(false);
    setHasError(false);
  };


  return (
    <div className="audio-player-container">
      <div className="audio-player-header">
        <h3>🎧 AI Generated Audio</h3>
        <p>Listen to the AI-generated audio explanation of your study material</p>
      </div>
      
      <div className="audio-player">
        <div className="audio-controls">
          <button 
            className="play-pause-btn"
            onClick={handlePlayPause}
            disabled={hasError || isLoading}
          >
            {isLoading ? '⏳' : hasError ? '❌' : isPlaying ? '⏸️' : '▶️'}
          </button>
          
          <div className="audio-info">
            <p className="audio-status">
              {isPlaying ? '🔊 Playing...' : '⏸️ Paused'}
            </p>
          </div>
        </div>
        
        <audio
          ref={audioRef}
          onLoadedMetadata={handleLoadedMetadata}
          onEnded={handleEnded}
          onError={handleError}
          onCanPlay={handleCanPlay}
          preload="metadata"
        >
          <source src="/audio/ElevenLabs_2025-10-12T11_56_37_Rachel_pre_sp100_s50_sb75_se0_b_m2.mp3" type="audio/mpeg" />
          Your browser does not support the audio element.
        </audio>
      </div>
      
      {/* Audio Transcript */}
      <div className="audio-transcript">
        <h4>📄 Audio Transcript</h4>
        <div className="transcript-content">
          <p>
            Data structures are the backbone of computer science. They define how data is organized, stored, and accessed efficiently.
          </p>
          <p>
            Linear structures like arrays, linked lists, stacks, and queues arrange data in sequence. Arrays are fast for access but fixed in size; linked lists are flexible but slower; stacks follow the "last in, first out" rule, while queues follow "first in, first out."
          </p>
          <p>
            Non-linear structures, such as trees and graphs, represent data in hierarchies or networks. Trees organize information like folders on a computer, and graphs show relationships — for example, in social networks or maps.
          </p>
          <p>
            Hash tables store data as key–value pairs and allow near-instant lookups, making them perfect for databases and caching.
          </p>
          <p>
            Each structure has strengths and weaknesses. Choosing the right one depends on the problem you need to solve.
          </p>
          <p>
            In short, mastering data structures means writing faster, smarter, and more efficient code.
          </p>
        </div>
      </div>
      
    </div>
  );
};

export default AudioPlayer;
