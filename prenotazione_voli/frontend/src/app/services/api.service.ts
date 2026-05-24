import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { Volo } from '../models/volo.model';
import { Prenotazione } from '../models/prenotazione.model';
import { Compagnia } from '../models/compagnia.model';
import { Aeroporto } from '../models/aeroporto.model';

@Injectable({ providedIn: 'root' })
export class ApiService {

  // ← cambia solo qui quando cambia l'URL del backend
  private BASE_URL = 'https://silver-space-system-q77ww9xprqw5c9xg7-5000.app.github.dev/api';

  constructor(private http: HttpClient) {}

  // VOLI
  getVoli(filtri?: { partenza?: string; arrivo?: string; data?: string }): Observable<Volo[]> {
    let params = new HttpParams();
    if (filtri?.partenza) params = params.set('partenza', filtri.partenza);
    if (filtri?.arrivo)   params = params.set('arrivo', filtri.arrivo);
    if (filtri?.data)     params = params.set('data', filtri.data);
    return this.http.get<Volo[]>(`${this.BASE_URL}/voli`, { params });
  }

  getVolo(id: number): Observable<Volo> {
    return this.http.get<Volo>(`${this.BASE_URL}/voli/${id}`);
  }

  // PRENOTAZIONI
  getPrenotazioniVolo(idVolo: number): Observable<Prenotazione[]> {
    return this.http.get<Prenotazione[]>(`${this.BASE_URL}/voli/${idVolo}/prenotazioni`);
  }

  creaPrenotazione(p: Prenotazione): Observable<any> {
    return this.http.post(`${this.BASE_URL}/prenotazioni`, p);
  }

  // COMPAGNIE
  getCompagnie(): Observable<Compagnia[]> {
    return this.http.get<Compagnia[]>(`${this.BASE_URL}/compagnie`);
  }

  // AEROPORTI
  getAeroporti(): Observable<Aeroporto[]> {
    return this.http.get<Aeroporto[]>(`${this.BASE_URL}/aeroporti`);
  }
}