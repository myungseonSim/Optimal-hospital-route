'use client';
import { useEffect, useRef } from 'react';

type Marker = { lat: number; lng: number; label?: string };

export default function Map({ markers }: { markers: Marker[] }) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // @ts-ignore
    if (!window.kakao || !ref.current) return;
    // @ts-ignore
    window.kakao.maps.load(() => {
      // @ts-ignore
      const kakao = window.kakao;
      const center = markers[0] ?? { lat: 37.5665, lng: 126.9780 };
      const map = new kakao.maps.Map(ref.current, {
        center: new kakao.maps.LatLng(center.lat, center.lng),
        level: 5,
      });
      markers.forEach((m) => {
        const marker = new kakao.maps.Marker({
          map,
          position: new kakao.maps.LatLng(m.lat, m.lng),
        });
        if (m.label) {
          const iw = new kakao.maps.InfoWindow({ content: `<div style="padding:4px;">${m.label}</div>` });
          iw.open(map, marker);
        }
      });
    });
  }, [markers]);

  return <div ref={ref} style={{ width: '100%', height: 500 }} />;
}