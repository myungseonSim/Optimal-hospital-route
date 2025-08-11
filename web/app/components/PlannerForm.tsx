'use client';
import { useState } from 'react';

const BACKEND = process.env.NEXT_PUBLIC_BACKEND_URL || process.env.BACKEND_URL || 'http://localhost:8000';

type Place = { name: string; lat: number; lng: number; address?: string };

export default function PlannerForm({ onPlan }: { onPlan: (ordered: number[]) => void }) {
  const [start, setStart] = useState<Place>({ name: '서울시청', lat: 37.5668242, lng: 126.9786523 });
  const [candidates, setCandidates] = useState<Place[]>([
    { name: '후보1', lat: 37.565, lng: 126.982 },
    { name: '후보2', lat: 37.561, lng: 126.99 },
    { name: '후보3', lat: 37.571, lng: 126.976 }
  ]);

  const plan = async () => {
    const body = {
      date: new Date().toISOString().slice(0,10),
      transport: 'car',
      start,
      end: start,
      todos: [],
      candidates
    };
    const r = await fetch(`${BACKEND}/plan`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
    if (!r.ok) { alert('계획 생성 실패'); return; }
    const data = await r.json();
    onPlan(data.ordered_indices);
  };

  return (
    <div className="space-y-2">
      <div className="text-sm opacity-70">샘플 좌표로 테스트합니다. 후보를 추가/수정한 뒤 "최적화"를 눌러보세요.</div>
      <button onClick={plan} className="px-3 py-2 rounded bg-black text-white">최적화</button>
    </div>
  );
}