import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { ActivatedRoute, RouterLink } from '@angular/router';
import { ApiService } from '../../services/api.service';
import { Volo } from '../../models/volo.model';
import { Prenotazione } from '../../models/prenotazione.model';

@Component({
  selector: 'app-dettaglio-volo',
  standalone: true,
  imports: [CommonModule, RouterLink],
  templateUrl: './dettaglio-volo.html'
})
export class DettaglioVoloComponent implements OnInit {
  volo: Volo | null = null;
  prenotazioni: Prenotazione[] = [];
  caricamento = true;
  errore = '';

  constructor(
    private api: ApiService,
    private route: ActivatedRoute,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.api.getVolo(id).subscribe({
      next: (v) => {
        this.volo = v;
        this.caricamento = false;
        this.cdr.detectChanges();
        this.api.getPrenotazioniVolo(id).subscribe({
          next: (p) => {
            this.prenotazioni = p;
            this.cdr.detectChanges();
          },
          error: () => {}
        });
      },
      error: () => {
        this.errore = 'Volo non trovato.';
        this.caricamento = false;
        this.cdr.detectChanges();
      }
    });
  }
}