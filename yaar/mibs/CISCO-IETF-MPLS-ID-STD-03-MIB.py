# SNMP MIB module (CISCO-IETF-MPLS-ID-STD-03-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-MPLS-ID-STD-03-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:32:53 2026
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

(CMplsGlobalId,
 CMplsIccId,
 CMplsNodeId) = mibBuilder.importSymbols(
    "CISCO-MPLS-TC-EXT-STD-MIB",
    "CMplsGlobalId",
    "CMplsIccId",
    "CMplsNodeId")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(mplsStdMIB,) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "mplsStdMIB")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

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
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

cmplsIdStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 147)
)
if mibBuilder.loadTexts:
    cmplsIdStdMIB.setRevisions(
        ("2012-04-08 00:00",)
    )
if mibBuilder.loadTexts:
    cmplsIdStdMIB.setLastUpdated("201206070000Z")
if mibBuilder.loadTexts:
    cmplsIdStdMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    cmplsIdStdMIB.setContactInfo("Venkatesan Mahalingam Dell Inc, 350 Holger way, San Jose, CA, USA Email: venkat.mahalingams@gmail.com Kannan KV Sampath Aricent, India Email: Kannan.Sampath@aricent.com Sam Aldrin Huawei Technologies 2330 Central Express Way, Santa Clara, CA 95051, USA Email: aldrin.ietf@gmail.com Thomas D. Nadeau Juniper Networks 10 Technology Park Drive, Westford, MA 01886 Email: tnadeau@juniper.net")
if mibBuilder.loadTexts:
    cmplsIdStdMIB.setDescription("Copyright (c) 2012 IETF Trust and the persons identified as the document authors. All rights reserved. This MIB module contains generic object definitions for MPLS Traffic Engineering in transport networks. This module is a cisco-ized version of the IETF draft: draft-ietf-mpls-tp-te-mib-03.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmplsIdNotifications_ObjectIdentity = ObjectIdentity
cmplsIdNotifications = _CmplsIdNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 0)
)
_CmplsIdObjects_ObjectIdentity = ObjectIdentity
cmplsIdObjects = _CmplsIdObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 1)
)
_CmplsGlobalId_Type = CMplsGlobalId
_CmplsGlobalId_Object = MibScalar
cmplsGlobalId = _CmplsGlobalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 1, 1),
    _CmplsGlobalId_Type()
)
cmplsGlobalId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsGlobalId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsGlobalId.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsGlobalId.setDescription("This object allows the administrator to assign a unique operator identifier also called MPLS-TP Global_ID.")
_CmplsIcc_Type = CMplsIccId
_CmplsIcc_Object = MibScalar
cmplsIcc = _CmplsIcc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 1, 2),
    _CmplsIcc_Type()
)
cmplsIcc.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsIcc.setStatus("current")
if mibBuilder.loadTexts:
    cmplsIcc.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsIcc.setDescription("This object allows the operator or service provider to assign a unique MPLS-TP ITU-T Carrier Code (ICC) to a network.")
_CmplsNodeId_Type = CMplsNodeId
_CmplsNodeId_Object = MibScalar
cmplsNodeId = _CmplsNodeId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 1, 3),
    _CmplsNodeId_Type()
)
cmplsNodeId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmplsNodeId.setStatus("current")
if mibBuilder.loadTexts:
    cmplsNodeId.setReference("MPLS-TP Identifiers [RFC6370].")
if mibBuilder.loadTexts:
    cmplsNodeId.setDescription("This object allows the operator or service provider to assign a unique MPLS-TP Node_ID. The Node_ID is assigned within the scope of the Global_ID.")
_CmplsIdConformance_ObjectIdentity = ObjectIdentity
cmplsIdConformance = _CmplsIdConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 2)
)
_CmplsIdGroups_ObjectIdentity = ObjectIdentity
cmplsIdGroups = _CmplsIdGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 2, 1)
)
_CmplsIdCompliances_ObjectIdentity = ObjectIdentity
cmplsIdCompliances = _CmplsIdCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 2, 2)
)

# Managed Objects groups

cmplsIdScalarGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 2, 1, 1)
)
cmplsIdScalarGroup.setObjects(
      *(("CISCO-IETF-MPLS-ID-STD-03-MIB", "cmplsGlobalId"),
        ("CISCO-IETF-MPLS-ID-STD-03-MIB", "cmplsNodeId"),
        ("CISCO-IETF-MPLS-ID-STD-03-MIB", "cmplsIcc"))
)
if mibBuilder.loadTexts:
    cmplsIdScalarGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsIdScalarGroup.setDescription("Scalar object needed to implement MPLS TP path.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmplsIdModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 2, 2, 1)
)
cmplsIdModuleFullCompliance.setObjects(
    ("CISCO-IETF-MPLS-ID-STD-03-MIB", "cmplsIdScalarGroup")
)
if mibBuilder.loadTexts:
    cmplsIdModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsIdModuleFullCompliance.setDescription("Compliance statement for agents that provide full support the MPLS-ID-STD-MIB module.")

cmplsIdModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 147, 2, 2, 2)
)
cmplsIdModuleReadOnlyCompliance.setObjects(
    ("CISCO-IETF-MPLS-ID-STD-03-MIB", "cmplsIdScalarGroup")
)
if mibBuilder.loadTexts:
    cmplsIdModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsIdModuleReadOnlyCompliance.setDescription("Compliance statement for agents that provide full support the MPLS-ID-STD-MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-MPLS-ID-STD-03-MIB",
    **{"cmplsIdStdMIB": cmplsIdStdMIB,
       "cmplsIdNotifications": cmplsIdNotifications,
       "cmplsIdObjects": cmplsIdObjects,
       "cmplsGlobalId": cmplsGlobalId,
       "cmplsIcc": cmplsIcc,
       "cmplsNodeId": cmplsNodeId,
       "cmplsIdConformance": cmplsIdConformance,
       "cmplsIdGroups": cmplsIdGroups,
       "cmplsIdScalarGroup": cmplsIdScalarGroup,
       "cmplsIdCompliances": cmplsIdCompliances,
       "cmplsIdModuleFullCompliance": cmplsIdModuleFullCompliance,
       "cmplsIdModuleReadOnlyCompliance": cmplsIdModuleReadOnlyCompliance}
)
