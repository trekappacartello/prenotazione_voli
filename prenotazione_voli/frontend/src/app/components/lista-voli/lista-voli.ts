import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';
import { ApiService } from '../../services/api.service';
import { Volo } from '../../models/volo.model';

@Component({
  selector: 'app-lista-voli',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './lista-voli.html'
})
export class ListaVoliComponent implements OnInit {
  voli: Volo[] = [];
  caricamento = false;
  errore = '';

  filtroPartenza = '';
  filtroArrivo = '';
  filtroData = '';

  constructor(private api: ApiService, private cdr: ChangeDetectorRef) {}

  ngOnInit(): void {
    this.caricaVoli();
  }

  caricaVoli(): void {
    this.caricamento = true;
    this.errore = '';
    this.api.getVoli({
      partenza: this.filtroPartenza,
      arrivo: this.filtroArrivo,
      data: this.filtroData
    }).subscribe({
      next: (data) => {
        this.voli = data;
        this.caricamento = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.errore = 'Errore nel caricamento dei voli.';
        this.caricamento = false;
        this.cdr.detectChanges();
      }
    });
  }

  resetFiltri(): void {
    this.filtroPartenza = '';
    this.filtroArrivo = '';
    this.filtroData = '';
    this.caricaVoli();
  }
}