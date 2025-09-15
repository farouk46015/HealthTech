import PatientDetail from "../../../components/PatientDetail";

interface PageProps {
  params: {
    id: string;
  };
}

export default function PatientDetailPage({ params }: PageProps) {
  return <PatientDetail patientId={params.id} />;
}
