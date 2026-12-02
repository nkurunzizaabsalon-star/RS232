//---------------------------------------------------------------------------

#include <vcl.h>
#pragma hdrstop

#include "Unit4.h"
//---------------------------------------------------------------------------
#pragma package(smart_init)
#pragma resource "*.dfm"
TForm4 *Form4;
//---------------------------------------------------------------------------
  // Envoie un message terminé par \r
void EnvoyerMessage(HANDLE port, AnsiString texte)
{
    AnsiString msg = texte + "\r";
    DWORD ecrits;
    WriteFile(port, msg.c_str(), msg.Length(), &ecrits, NULL);
}

// Lit une ligne jusqu'à \n (ou jusqu'à la fin du délai d'attente)
AnsiString LireLigne(HANDLE port)
{
    AnsiString ligne = "";
    char c;
    DWORD lus;
    while (ReadFile(port, &c, 1, &lus, NULL) && lus == 1)
    {
        if (c == '\n') break;
        if (c != '\r') ligne += AnsiString(c);
    }
    return ligne;
}

__fastcall TForm4::TForm4(TComponent* Owner)
	: TForm(Owner)
{
}
//---------------------------------------------------------------------------
void __fastcall TForm4::FormCreate(TObject *Sender)
{
     hPort = CreateFileA("COM1", GENERIC_READ | GENERIC_WRITE, 0, NULL,
                        OPEN_EXISTING, 0, NULL);
    if (hPort == INVALID_HANDLE_VALUE)
    {
        MemoReponses->Lines->Add("Erreur : impossible d'ouvrir COM1");
        return;
    }

    DCB dcb;
    dcb.DCBlength = sizeof(DCB);
    GetCommState(hPort, &dcb);
    dcb.BaudRate = 9600;
    dcb.ByteSize = 8;
    dcb.Parity = NOPARITY;
    dcb.StopBits = ONESTOPBIT;
    SetCommState(hPort, &dcb);

    COMMTIMEOUTS delais;
    delais.ReadIntervalTimeout = 50;
    delais.ReadTotalTimeoutMultiplier = 0;
    delais.ReadTotalTimeoutConstant = 1000;
    delais.WriteTotalTimeoutMultiplier = 0;
    delais.WriteTotalTimeoutConstant = 1000;
    SetCommTimeouts(hPort, &delais);

    MemoReponses->Lines->Add("Port COM1 ouvert (9600, 8N1)");
}
//---------------------------------------------------------------------------

void __fastcall TForm4::ButtonConnexionClick(TObject *Sender)
{
       if (hPort == INVALID_HANDLE_VALUE)
    {
        MemoReponses->Lines->Add("Le port n'est pas ouvert");
        return;
    }

    AnsiString msg = AnsiString("ID;") + AnsiString(EditNom->Text)
                     + ";" + AnsiString(EditMdp->Text);
    EnvoyerMessage(hPort, msg);
    MemoReponses->Lines->Add("Envoyé : ID;" + AnsiString(EditNom->Text) + ";***");

    AnsiString reponse = LireLigne(hPort);
    if (reponse == "")
        MemoReponses->Lines->Add("Pas de réponse du serveur");
    else
        MemoReponses->Lines->Add("Reçu : " + reponse);
}
//---------------------------------------------------------------------------

void __fastcall TForm4::ButtonEnvoyerClick(TObject *Sender)
{
     if (hPort == INVALID_HANDLE_VALUE)
    {
        MemoReponses->Lines->Add("Le port n'est pas ouvert");
        return;
    }

    AnsiString cmd = AnsiString(EditCommande->Text);
    EnvoyerMessage(hPort, cmd);
    MemoReponses->Lines->Add("Envoyé : " + cmd);

    AnsiString ligne = LireLigne(hPort);
    if (ligne == "")
        MemoReponses->Lines->Add("Pas de réponse du serveur");
    while (ligne != "")
    {
        MemoReponses->Lines->Add("Reçu : " + ligne);
        if (ligne == "FIN" || ligne.Pos("OK;") == 1 || ligne.Pos("ERREUR;") == 1)
            break;
        ligne = LireLigne(hPort);
    }
}
//---------------------------------------------------------------------------

