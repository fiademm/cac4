import React, { useState } from 'react';
  import { uploadPolicy } from '../services/opaService';

  export default function PolicyEditor() {
    const [name, setName] = useState('');
    const [content, setContent] = useState('');
    const [status, setStatus] = useState('');

    const handleSave = async () => {
      const success = await uploadPolicy(name, content);
      setStatus(success ? 'Uploaded' : 'Error');
    };

    return (
      <div>
        <input placeholder="Policy Name" value={name} onChange={e => setName(e.target.value)} />
        <textarea placeholder="Rego policy" value={content} onChange={e => setContent(e.target.value)} />
        <button onClick={handleSave}>Save</button>
        <p>{status}</p>
      </div>
    );
  }