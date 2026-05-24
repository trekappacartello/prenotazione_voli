import { Routes } from '@angular/router';
import { ListaVoliComponent } from './components/lista-voli/lista-voli';
import { DettaglioVoloComponent } from './components/dettaglio-volo/dettaglio-volo';
import { FormPrenotazioneComponent } from './components/form-prenotazione/form-prenotazione';

export const routes: Routes = [
  { path: '', redirectTo: 'voli', pathMatch: 'full' },
  { path: 'voli', component: ListaVoliComponent },
  { path: 'voli/:id', component: DettaglioVoloComponent },
  { path: 'voli/:id/prenota', component: FormPrenotazioneComponent }
];