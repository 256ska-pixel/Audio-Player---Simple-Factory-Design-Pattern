from .products import MP3Player, FLACPlayer, WAVPlayer


class AudioPlayerFactory:

    @staticmethod
    def create_audio_player(audio_format, volume, playBackRate):
        if audio_format.value == "mp3":
            return MP3Player(volume, playBackRate)

        elif audio_format.value == "flac":
            return FLACPlayer(volume, playBackRate)

        elif audio_format.value == "wav":
            return WAVPlayer(volume, playBackRate)

        else:
            raise ValueError("Invalid audio format")