import React from 'react';
//   import Navbar from './components/Navbar';
  import PolicyList from './components/PolicyList';
  import PolicyEditor from './components/PolicyEditor';

  export default function App() {
    return (
      <>
        {/* <Navbar /> */}
        <div className="container mx-auto p-4">
          <PolicyEditor />
          <PolicyList />
        </div>
      </>
    );
  }