'use client';
import { useMemo, useState } from 'react';
import Map from './components/Map';
import PlannerForm from './components/PlannerForm';

export default function Page() {
  const [ordered, setOrdered] = useState<number[]>([]);
  const candidates = useMemo(() => ([
    { name: '후보1', lat: 37.565, lng: 126.982 },
    { name: '후보2', lat: 37.561, lng: 126.99 },
    { name: '후보3', lat: 37.571, lng: 126.976 }
  ]), []);

  const markers = useMemo(() => {
    const seq = ordered.length ? ordered : [0,1,2];
    return [
      { lat: 37.5668242, lng: 126.9786523, label: '출발/도착' },
      ...seq.map((i, idx) => ({ lat: candidates[i].lat, lng: candidates[i].lng, label: `${idx+1}. ${candidates[i].name}` }))
    ];
  }, [ordered, candidates]);

  return (
    <main style={{ maxWidth: 900, margin: '0 auto', padding: 24 }}>
      <h1 style={{ fontSize: 24, fontWeight: 700 }}>HIRA Route Planner (MVP)</h1>
      <p style={{ opacity: .7 }}>Codespaces에서 백엔드(8000) + 프런트(3000)를 띄워 샘플 최적화와 지도 표시를 테스트합니다.</p>
      <div style={{ margin: '16px 0' }}>
        <PlannerForm onPlan={setOrdered} />
      </div>
      <Map markers={markers} />
    </main>
  );
}