import { loadFont } from "@remotion/fonts";
import { CalculateMetadataFunction, Composition, staticFile } from "remotion";
import { EpisodeComp, EpisodeProps } from "./pce/Episode";
import { fetchEpisode } from "./pce/load";

loadFont({ family: "Poppins", url: staticFile("fonts/Poppins-Bold.ttf"), weight: "700" });
loadFont({ family: "Archivo Black", url: staticFile("fonts/ArchivoBlack-Regular.ttf") });

const calculateMetadata: CalculateMetadataFunction<EpisodeProps> = async ({ props }) => {
  const ep = await fetchEpisode(props.id);
  return { durationInFrames: ep.durationInFrames, fps: ep.fps, width: ep.width, height: ep.height };
};

// Palitoons Cinematic Engine — composições Remotion
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Episode" component={EpisodeComp} durationInFrames={540} fps={30} width={1080} height={1920}
      defaultProps={{ id: "E008", debug: false }} calculateMetadata={calculateMetadata} />
  </>
);
