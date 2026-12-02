object Form4: TForm4
  Left = 0
  Top = 0
  Caption = 'Form4'
  ClientHeight = 517
  ClientWidth = 671
  Color = clBtnFace
  Font.Charset = DEFAULT_CHARSET
  Font.Color = clWindowText
  Font.Height = -11
  Font.Name = 'Tahoma'
  Font.Style = []
  OldCreateOrder = False
  OnCreate = FormCreate
  PixelsPerInch = 96
  TextHeight = 13
  object EditNom: TEdit
    Left = 224
    Top = 72
    Width = 121
    Height = 21
    TabOrder = 0
  end
  object EditMdp: TEdit
    Left = 224
    Top = 112
    Width = 121
    Height = 21
    PasswordChar = '*'
    TabOrder = 1
  end
  object ButtonConnexion: TButton
    Left = 232
    Top = 224
    Width = 75
    Height = 25
    Caption = 'Connexion'
    TabOrder = 2
    OnClick = ButtonConnexionClick
  end
  object EditCommande: TEdit
    Left = 224
    Top = 152
    Width = 121
    Height = 21
    TabOrder = 3
  end
  object ButtonEnvoyer: TButton
    Left = 232
    Top = 193
    Width = 75
    Height = 25
    Caption = 'Envoyer'
    TabOrder = 4
    OnClick = ButtonEnvoyerClick
  end
  object MemoReponses: TMemo
    Left = 48
    Top = 276
    Width = 537
    Height = 233
    ReadOnly = True
    TabOrder = 5
  end
end
