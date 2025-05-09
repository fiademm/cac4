import { react } from '@babel/types';
import React, { useEffect, useState } from 'react';
  import { fetchPolicies } from '../services/opaService';

  export default function PolicyList() {
    const [policies, setPolicies] = useState<string[]>([]);

    useEffect(() => {
      fetchPolicies().then(data => setPolicies(data.policies));
    }, []);

    return (
      <ul>
        {policies.map(name => <li key={name}>{name}</li>)}
      </ul>
    );
}