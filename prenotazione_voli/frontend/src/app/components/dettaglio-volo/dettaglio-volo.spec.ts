import { ComponentFixture, TestBed } from '@angular/core/testing';

import { DettaglioVolo } from './dettaglio-volo';

describe('DettaglioVolo', () => {
  let component: DettaglioVolo;
  let fixture: ComponentFixture<DettaglioVolo>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [DettaglioVolo],
    }).compileComponents();

    fixture = TestBed.createComponent(DettaglioVolo);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
