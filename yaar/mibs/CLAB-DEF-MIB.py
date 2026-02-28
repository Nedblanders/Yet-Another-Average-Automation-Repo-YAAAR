# SNMP MIB module (CLAB-DEF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CLAB-DEF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:57 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(DocsX509ASN1DEREncodedCertificate,) = mibBuilder.importSymbols(
    "DOCS-IETF-BPI2-MIB",
    "DocsX509ASN1DEREncodedCertificate")

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 enterprises,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

cableLabs = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 4491)
)
if mibBuilder.loadTexts:
    cableLabs.setRevisions(
        ("2007-01-19 17:00",
         "2005-04-08 17:00")
    )
if mibBuilder.loadTexts:
    cableLabs.setLastUpdated("200701191700Z")
if mibBuilder.loadTexts:
    cableLabs.setOrganization("Cable Television Laboratories, Inc.")
if mibBuilder.loadTexts:
    cableLabs.setContactInfo("Postal: Cable Television Laboratories 858 Coal Creek Circle Louisville, Colorado 80027-9750 U.S.A. Phone: +1 303-661-9100 Fax: +1 303-661-9199 E-mail: mibs@cablelabs.com")
if mibBuilder.loadTexts:
    cableLabs.setDescription("This MIB module defines the namespace organization for the CableLabs enterprise OID registry. Copyright 1999-2007 Cable Television Laboratories, Inc. All rights reserved.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_ClabFunction_ObjectIdentity = ObjectIdentity
clabFunction = _ClabFunction_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 1)
)
_ClabFuncMib2_ObjectIdentity = ObjectIdentity
clabFuncMib2 = _ClabFuncMib2_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 1, 1)
)
_ClabFuncProprietary_ObjectIdentity = ObjectIdentity
clabFuncProprietary = _ClabFuncProprietary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 1, 2)
)
_ClabProject_ObjectIdentity = ObjectIdentity
clabProject = _ClabProject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2)
)
_ClabProjDocsis_ObjectIdentity = ObjectIdentity
clabProjDocsis = _ClabProjDocsis_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1)
)
_DsgMIB_ObjectIdentity = ObjectIdentity
dsgMIB = _DsgMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 1)
)
_DocsLoadBalanceMib_ObjectIdentity = ObjectIdentity
docsLoadBalanceMib = _DocsLoadBalanceMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 2)
)
_DsgIfMIB_ObjectIdentity = ObjectIdentity
dsgIfMIB = _DsgIfMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 3)
)
_DsgIfStdMib_ObjectIdentity = ObjectIdentity
dsgIfStdMib = _DsgIfStdMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 4)
)
_DocsIfExt2Mib_ObjectIdentity = ObjectIdentity
docsIfExt2Mib = _DocsIfExt2Mib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 5)
)
_DocsIfMCmtsMib_ObjectIdentity = ObjectIdentity
docsIfMCmtsMib = _DocsIfMCmtsMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 6)
)
_DtiMib_ObjectIdentity = ObjectIdentity
dtiMib = _DtiMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 7)
)
_DocsL2vpnMIB_ObjectIdentity = ObjectIdentity
docsL2vpnMIB = _DocsL2vpnMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 8)
)
_DocsDiagMib_ObjectIdentity = ObjectIdentity
docsDiagMib = _DocsDiagMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 9)
)
_DocsSubmgt3Mib_ObjectIdentity = ObjectIdentity
docsSubmgt3Mib = _DocsSubmgt3Mib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 10)
)
_DocsSecMib_ObjectIdentity = ObjectIdentity
docsSecMib = _DocsSecMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 11)
)
_DocsTestMIB_ObjectIdentity = ObjectIdentity
docsTestMIB = _DocsTestMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 12)
)
_SledMib_ObjectIdentity = ObjectIdentity
sledMib = _SledMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 13)
)
_EsafeMib_ObjectIdentity = ObjectIdentity
esafeMib = _EsafeMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 14)
)
_TeaPwMIB_ObjectIdentity = ObjectIdentity
teaPwMIB = _TeaPwMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 15)
)
_TeaPwTDMMIB_ObjectIdentity = ObjectIdentity
teaPwTDMMIB = _TeaPwTDMMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 16)
)
_TeaPwTcMIB_ObjectIdentity = ObjectIdentity
teaPwTcMIB = _TeaPwTcMIB_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 17)
)
_DocsMcastMib_ObjectIdentity = ObjectIdentity
docsMcastMib = _DocsMcastMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 18)
)
_DocsMcastAuthMib_ObjectIdentity = ObjectIdentity
docsMcastAuthMib = _DocsMcastAuthMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 19)
)
_DocsIf3Mib_ObjectIdentity = ObjectIdentity
docsIf3Mib = _DocsIf3Mib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 20)
)
_DocsQos3Mib_ObjectIdentity = ObjectIdentity
docsQos3Mib = _DocsQos3Mib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 1, 21)
)
_ClabProjPacketCable_ObjectIdentity = ObjectIdentity
clabProjPacketCable = _ClabProjPacketCable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2)
)
_PktcMtaMib_ObjectIdentity = ObjectIdentity
pktcMtaMib = _PktcMtaMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 1)
)
_PktcSigMib_ObjectIdentity = ObjectIdentity
pktcSigMib = _PktcSigMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 2)
)
_PktcEventMib_ObjectIdentity = ObjectIdentity
pktcEventMib = _PktcEventMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 3)
)
_PktcSecurity_ObjectIdentity = ObjectIdentity
pktcSecurity = _PktcSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 4)
)
_PktcLawfulIntercept_ObjectIdentity = ObjectIdentity
pktcLawfulIntercept = _PktcLawfulIntercept_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 5)
)
_PktcEnhancements_ObjectIdentity = ObjectIdentity
pktcEnhancements = _PktcEnhancements_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 6)
)
_PktcEnMtaMib_ObjectIdentity = ObjectIdentity
pktcEnMtaMib = _PktcEnMtaMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 6, 1)
)
_PktcEnSigMib_ObjectIdentity = ObjectIdentity
pktcEnSigMib = _PktcEnSigMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 6, 2)
)
_PktcEnEventMib_ObjectIdentity = ObjectIdentity
pktcEnEventMib = _PktcEnEventMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 6, 3)
)
_PktcEnSecurityMib_ObjectIdentity = ObjectIdentity
pktcEnSecurityMib = _PktcEnSecurityMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 6, 4)
)
_PktcPACMMibs_ObjectIdentity = ObjectIdentity
pktcPACMMibs = _PktcPACMMibs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 7)
)
_PktcPACMTC_ObjectIdentity = ObjectIdentity
pktcPACMTC = _PktcPACMTC_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 7, 1)
)
_PktcPACMUEMib_ObjectIdentity = ObjectIdentity
pktcPACMUEMib = _PktcPACMUEMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 7, 2)
)
_PktcPACMUserMib_ObjectIdentity = ObjectIdentity
pktcPACMUserMib = _PktcPACMUserMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 7, 3)
)
_PktcServiceMibs_ObjectIdentity = ObjectIdentity
pktcServiceMibs = _PktcServiceMibs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 8)
)
_PktcSupportMibs_ObjectIdentity = ObjectIdentity
pktcSupportMibs = _PktcSupportMibs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 9)
)
_PktcESSupportMibs_ObjectIdentity = ObjectIdentity
pktcESSupportMibs = _PktcESSupportMibs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 2, 9, 1)
)
_ClabProjOpenCable_ObjectIdentity = ObjectIdentity
clabProjOpenCable = _ClabProjOpenCable_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 3)
)
_ClabProjCableHome_ObjectIdentity = ObjectIdentity
clabProjCableHome = _ClabProjCableHome_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4)
)
_CabhPsDevMib_ObjectIdentity = ObjectIdentity
cabhPsDevMib = _CabhPsDevMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 1)
)
_CabhSecMib_ObjectIdentity = ObjectIdentity
cabhSecMib = _CabhSecMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 2)
)
_CabhCapMib_ObjectIdentity = ObjectIdentity
cabhCapMib = _CabhCapMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 3)
)
_CabhCdpMib_ObjectIdentity = ObjectIdentity
cabhCdpMib = _CabhCdpMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 4)
)
_CabhCtpMib_ObjectIdentity = ObjectIdentity
cabhCtpMib = _CabhCtpMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 5)
)
_CabhQosMib_ObjectIdentity = ObjectIdentity
cabhQosMib = _CabhQosMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 6)
)
_CabhCsaMib_ObjectIdentity = ObjectIdentity
cabhCsaMib = _CabhCsaMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 7)
)
_CabhQos2Mib_ObjectIdentity = ObjectIdentity
cabhQos2Mib = _CabhQos2Mib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 2, 4, 8)
)
_ClabSecurity_ObjectIdentity = ObjectIdentity
clabSecurity = _ClabSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 3)
)
_ClabSecCertObject_ObjectIdentity = ObjectIdentity
clabSecCertObject = _ClabSecCertObject_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 3, 1)
)
_ClabSrvcPrvdrRootCACert_Type = DocsX509ASN1DEREncodedCertificate
_ClabSrvcPrvdrRootCACert_Object = MibScalar
clabSrvcPrvdrRootCACert = _ClabSrvcPrvdrRootCACert_Object(
    (1, 3, 6, 1, 4, 1, 4491, 3, 1, 1),
    _ClabSrvcPrvdrRootCACert_Type()
)
clabSrvcPrvdrRootCACert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clabSrvcPrvdrRootCACert.setStatus("current")
if mibBuilder.loadTexts:
    clabSrvcPrvdrRootCACert.setReference("CableLabs CableHome Specification; CableLabs PacketCable Security Specification.")
if mibBuilder.loadTexts:
    clabSrvcPrvdrRootCACert.setDescription("The X509 DER-encoded CableLabs Service Provider Root CA Certificate.")
_ClabCVCRootCACert_Type = DocsX509ASN1DEREncodedCertificate
_ClabCVCRootCACert_Object = MibScalar
clabCVCRootCACert = _ClabCVCRootCACert_Object(
    (1, 3, 6, 1, 4, 1, 4491, 3, 1, 2),
    _ClabCVCRootCACert_Type()
)
clabCVCRootCACert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clabCVCRootCACert.setStatus("current")
if mibBuilder.loadTexts:
    clabCVCRootCACert.setReference("CableLabs CableHome Specification; CableLabs PacketCable Security Specification.")
if mibBuilder.loadTexts:
    clabCVCRootCACert.setDescription("The X509 DER-encoded CableLabs CVC Root CA Certificate.")
_ClabCVCCACert_Type = DocsX509ASN1DEREncodedCertificate
_ClabCVCCACert_Object = MibScalar
clabCVCCACert = _ClabCVCCACert_Object(
    (1, 3, 6, 1, 4, 1, 4491, 3, 1, 3),
    _ClabCVCCACert_Type()
)
clabCVCCACert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clabCVCCACert.setStatus("current")
if mibBuilder.loadTexts:
    clabCVCCACert.setReference("CableLabs CableHome Specification; CableLabs PacketCable Security Specification.")
if mibBuilder.loadTexts:
    clabCVCCACert.setDescription("The X509 DER-encoded CableLabs CVC CA Certificate.")
_ClabMfgCVCCert_Type = DocsX509ASN1DEREncodedCertificate
_ClabMfgCVCCert_Object = MibScalar
clabMfgCVCCert = _ClabMfgCVCCert_Object(
    (1, 3, 6, 1, 4, 1, 4491, 3, 1, 4),
    _ClabMfgCVCCert_Type()
)
clabMfgCVCCert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clabMfgCVCCert.setStatus("current")
if mibBuilder.loadTexts:
    clabMfgCVCCert.setReference("CableLabs CableHome Specification; CableLabs PacketCable Security Specification.")
if mibBuilder.loadTexts:
    clabMfgCVCCert.setDescription("The X509 DER-encoded Manufacturer CVC Certificate.")
_ClabMfgCACert_Type = DocsX509ASN1DEREncodedCertificate
_ClabMfgCACert_Object = MibScalar
clabMfgCACert = _ClabMfgCACert_Object(
    (1, 3, 6, 1, 4, 1, 4491, 3, 1, 5),
    _ClabMfgCACert_Type()
)
clabMfgCACert.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    clabMfgCACert.setStatus("current")
if mibBuilder.loadTexts:
    clabMfgCACert.setReference("CableLabs CableHome Specification; CableLabs PacketCable Security Specification.")
if mibBuilder.loadTexts:
    clabMfgCACert.setDescription("The X509 DER-encoded Manufacturer CA Certificate.")
_ClabCommonMibs_ObjectIdentity = ObjectIdentity
clabCommonMibs = _ClabCommonMibs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4)
)
_ClabUpsMib_ObjectIdentity = ObjectIdentity
clabUpsMib = _ClabUpsMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 1)
)
_ClabTopoMib_ObjectIdentity = ObjectIdentity
clabTopoMib = _ClabTopoMib_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 4491, 4, 2)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CLAB-DEF-MIB",
    **{"cableLabs": cableLabs,
       "clabFunction": clabFunction,
       "clabFuncMib2": clabFuncMib2,
       "clabFuncProprietary": clabFuncProprietary,
       "clabProject": clabProject,
       "clabProjDocsis": clabProjDocsis,
       "dsgMIB": dsgMIB,
       "docsLoadBalanceMib": docsLoadBalanceMib,
       "dsgIfMIB": dsgIfMIB,
       "dsgIfStdMib": dsgIfStdMib,
       "docsIfExt2Mib": docsIfExt2Mib,
       "docsIfMCmtsMib": docsIfMCmtsMib,
       "dtiMib": dtiMib,
       "docsL2vpnMIB": docsL2vpnMIB,
       "docsDiagMib": docsDiagMib,
       "docsSubmgt3Mib": docsSubmgt3Mib,
       "docsSecMib": docsSecMib,
       "docsTestMIB": docsTestMIB,
       "sledMib": sledMib,
       "esafeMib": esafeMib,
       "teaPwMIB": teaPwMIB,
       "teaPwTDMMIB": teaPwTDMMIB,
       "teaPwTcMIB": teaPwTcMIB,
       "docsMcastMib": docsMcastMib,
       "docsMcastAuthMib": docsMcastAuthMib,
       "docsIf3Mib": docsIf3Mib,
       "docsQos3Mib": docsQos3Mib,
       "clabProjPacketCable": clabProjPacketCable,
       "pktcMtaMib": pktcMtaMib,
       "pktcSigMib": pktcSigMib,
       "pktcEventMib": pktcEventMib,
       "pktcSecurity": pktcSecurity,
       "pktcLawfulIntercept": pktcLawfulIntercept,
       "pktcEnhancements": pktcEnhancements,
       "pktcEnMtaMib": pktcEnMtaMib,
       "pktcEnSigMib": pktcEnSigMib,
       "pktcEnEventMib": pktcEnEventMib,
       "pktcEnSecurityMib": pktcEnSecurityMib,
       "pktcPACMMibs": pktcPACMMibs,
       "pktcPACMTC": pktcPACMTC,
       "pktcPACMUEMib": pktcPACMUEMib,
       "pktcPACMUserMib": pktcPACMUserMib,
       "pktcServiceMibs": pktcServiceMibs,
       "pktcSupportMibs": pktcSupportMibs,
       "pktcESSupportMibs": pktcESSupportMibs,
       "clabProjOpenCable": clabProjOpenCable,
       "clabProjCableHome": clabProjCableHome,
       "cabhPsDevMib": cabhPsDevMib,
       "cabhSecMib": cabhSecMib,
       "cabhCapMib": cabhCapMib,
       "cabhCdpMib": cabhCdpMib,
       "cabhCtpMib": cabhCtpMib,
       "cabhQosMib": cabhQosMib,
       "cabhCsaMib": cabhCsaMib,
       "cabhQos2Mib": cabhQos2Mib,
       "clabSecurity": clabSecurity,
       "clabSecCertObject": clabSecCertObject,
       "clabSrvcPrvdrRootCACert": clabSrvcPrvdrRootCACert,
       "clabCVCRootCACert": clabCVCRootCACert,
       "clabCVCCACert": clabCVCCACert,
       "clabMfgCVCCert": clabMfgCVCCert,
       "clabMfgCACert": clabMfgCACert,
       "clabCommonMibs": clabCommonMibs,
       "clabUpsMib": clabUpsMib,
       "clabTopoMib": clabTopoMib}
)
