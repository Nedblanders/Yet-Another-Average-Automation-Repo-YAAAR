# SNMP MIB module (CISCO-MPLS-LSR-EXT-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MPLS-LSR-EXT-STD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:57 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(mplsInSegmentGroup,
 mplsLsrNotificationGroup,
 mplsOutSegmentGroup,
 mplsPerfGroup,
 mplsXCGroup,
 mplsXCInSegmentIndex,
 mplsXCIndex,
 mplsXCOutSegmentIndex) = mibBuilder.importSymbols(
    "MPLS-LSR-STD-MIB",
    "mplsInSegmentGroup",
    "mplsLsrNotificationGroup",
    "mplsOutSegmentGroup",
    "mplsPerfGroup",
    "mplsXCGroup",
    "mplsXCInSegmentIndex",
    "mplsXCIndex",
    "mplsXCOutSegmentIndex")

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
 RowPointer,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "TextualConvention")


# MODULE-IDENTITY

cmplsLsrExtStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 145)
)
if mibBuilder.loadTexts:
    cmplsLsrExtStdMIB.setRevisions(
        ("2012-02-22 00:00",)
    )
if mibBuilder.loadTexts:
    cmplsLsrExtStdMIB.setLastUpdated("201204300000Z")
if mibBuilder.loadTexts:
    cmplsLsrExtStdMIB.setOrganization("Multiprotocol Label Switching (MPLS) Working Group")
if mibBuilder.loadTexts:
    cmplsLsrExtStdMIB.setContactInfo("Venkatesan Mahalingam Dell Inc, 350 Holger way, San Jose, CA, USA Email: venkat.mahalingams@gmail.com Kannan KV Sampath Aricent, India Email: Kannan.Sampath@aricent.com Sam Aldrin Huawei Technologies 2330 Central Express Way, Santa Clara, CA 95051, USA Email: aldrin.ietf@gmail.com Thomas D. Nadeau CA Technologies 273 Corporate Drive, Portsmouth, NH, USA Email: thomas.nadeau@ca.com")
if mibBuilder.loadTexts:
    cmplsLsrExtStdMIB.setDescription("Copyright (c) 2012 IETF Trust and the persons identified as the document authors. All rights reserved. This MIB module contains generic object definitions for MPLS LSR in transport networks.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmplsLsrExtNotifications_ObjectIdentity = ObjectIdentity
cmplsLsrExtNotifications = _CmplsLsrExtNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 0)
)
_CmplsLsrExtObjects_ObjectIdentity = ObjectIdentity
cmplsLsrExtObjects = _CmplsLsrExtObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 1)
)
_CmplsXCExtTable_Object = MibTable
cmplsXCExtTable = _CmplsXCExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 1, 1)
)
if mibBuilder.loadTexts:
    cmplsXCExtTable.setStatus("current")
if mibBuilder.loadTexts:
    cmplsXCExtTable.setReference("1. Multiprotocol Label Switching (MPLS) Label Switching Router (LSR) Management Information Base (MIB), RFC 3813.")
if mibBuilder.loadTexts:
    cmplsXCExtTable.setDescription("This table sparse augments the mplsXCTable of MPLS-LSR-STD-MIB [RFC3813] to provide MPLS-TP specific information about associated tunnel information")
_CmplsXCExtEntry_Object = MibTableRow
cmplsXCExtEntry = _CmplsXCExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 1, 1, 1)
)
cmplsXCExtEntry.setIndexNames(
    (0, "MPLS-LSR-STD-MIB", "mplsXCIndex"),
    (0, "MPLS-LSR-STD-MIB", "mplsXCInSegmentIndex"),
    (0, "MPLS-LSR-STD-MIB", "mplsXCOutSegmentIndex"),
)
if mibBuilder.loadTexts:
    cmplsXCExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmplsXCExtEntry.setReference("1. Multiprotocol Label Switching (MPLS) Label Switching Router (LSR) Management Information Base (MIB), RFC 3813.")
if mibBuilder.loadTexts:
    cmplsXCExtEntry.setDescription("An entry in this table extends the cross connect information represented by an entry in the mplsXCTable in MPLS-LSR-STD-MIB [RFC3813] through a sparse augmentation. An entry can be created by a network administrator via SNMP SET commands, or in response to signaling protocol events.")
_CmplsXCExtTunnelPointer_Type = RowPointer
_CmplsXCExtTunnelPointer_Object = MibTableColumn
cmplsXCExtTunnelPointer = _CmplsXCExtTunnelPointer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 1, 1, 1, 1),
    _CmplsXCExtTunnelPointer_Type()
)
cmplsXCExtTunnelPointer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsXCExtTunnelPointer.setStatus("current")
if mibBuilder.loadTexts:
    cmplsXCExtTunnelPointer.setReference("1. Multiprotocol Label Switching (MPLS) Label Switching Router (LSR) Management Information Base (MIB), RFC 3813.")
if mibBuilder.loadTexts:
    cmplsXCExtTunnelPointer.setDescription("This object indicates the back pointer to the tunnel entry segment. This object cannot be modified if mplsXCRowStatus for the corresponding entry in the mplsXCTable is active(1).")
_CmplsXCOppositeDirXCPtr_Type = RowPointer
_CmplsXCOppositeDirXCPtr_Object = MibTableColumn
cmplsXCOppositeDirXCPtr = _CmplsXCOppositeDirXCPtr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 1, 1, 1, 2),
    _CmplsXCOppositeDirXCPtr_Type()
)
cmplsXCOppositeDirXCPtr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmplsXCOppositeDirXCPtr.setStatus("current")
if mibBuilder.loadTexts:
    cmplsXCOppositeDirXCPtr.setReference("1. Multiprotocol Label Switching (MPLS) Label Switching Router (LSR) Management Information Base (MIB), RFC 3813.")
if mibBuilder.loadTexts:
    cmplsXCOppositeDirXCPtr.setDescription("This object indicates the pointer to the opposite direction XC entry. This object cannot be modified if mplsXCRowStatus for the corresponding entry in the mplsXCTable is active(1).")
_CmplsLsrExtConformance_ObjectIdentity = ObjectIdentity
cmplsLsrExtConformance = _CmplsLsrExtConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 2)
)
_CmplsLsrExtGroups_ObjectIdentity = ObjectIdentity
cmplsLsrExtGroups = _CmplsLsrExtGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 2, 1)
)
_CmplsLsrExtCompliances_ObjectIdentity = ObjectIdentity
cmplsLsrExtCompliances = _CmplsLsrExtCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 2, 2)
)

# Managed Objects groups

cmplsXCExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 2, 1, 1)
)
cmplsXCExtGroup.setObjects(
      *(("CISCO-MPLS-LSR-EXT-STD-MIB", "cmplsXCExtTunnelPointer"),
        ("CISCO-MPLS-LSR-EXT-STD-MIB", "cmplsXCOppositeDirXCPtr"))
)
if mibBuilder.loadTexts:
    cmplsXCExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmplsXCExtGroup.setDescription("This object should be supported in order to access the tunnel entry from XC entry.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmplsLsrExtModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 2, 2, 1)
)
cmplsLsrExtModuleFullCompliance.setObjects(
      *(("MPLS-LSR-STD-MIB", "mplsInSegmentGroup"),
        ("MPLS-LSR-STD-MIB", "mplsOutSegmentGroup"),
        ("MPLS-LSR-STD-MIB", "mplsXCGroup"),
        ("MPLS-LSR-STD-MIB", "mplsPerfGroup"),
        ("MPLS-LSR-STD-MIB", "mplsLsrNotificationGroup"),
        ("CISCO-MPLS-LSR-EXT-STD-MIB", "cmplsXCExtGroup"))
)
if mibBuilder.loadTexts:
    cmplsLsrExtModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsLsrExtModuleFullCompliance.setDescription("Compliance statement for agents that provide full support for MPLS-LSR-EXT-STD-MIB. The mandatory group has to be implemented by all LSRs that originate, terminate, or act as transit for TE-LSPs/tunnels. In addition, depending on the type of tunnels supported, other groups become mandatory as explained below.")

cmplsLsrExtModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 145, 2, 2, 2)
)
cmplsLsrExtModuleReadOnlyCompliance.setObjects(
      *(("MPLS-LSR-STD-MIB", "mplsInterfaceGroup"),
        ("MPLS-LSR-STD-MIB", "mplsInSegmentGroup"),
        ("MPLS-LSR-STD-MIB", "mplsOutSegmentGroup"),
        ("MPLS-LSR-STD-MIB", "mplsXCGroup"),
        ("MPLS-LSR-STD-MIB", "mplsPerfGroup"),
        ("CISCO-MPLS-LSR-EXT-STD-MIB", "cmplsXCExtGroup"))
)
if mibBuilder.loadTexts:
    cmplsLsrExtModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmplsLsrExtModuleReadOnlyCompliance.setDescription("Compliance requirement for implementations that only provide read-only support for MPLS-LSR-EXT-STD-MIB. Such devices can then be monitored but cannot be configured using this MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MPLS-LSR-EXT-STD-MIB",
    **{"cmplsLsrExtStdMIB": cmplsLsrExtStdMIB,
       "cmplsLsrExtNotifications": cmplsLsrExtNotifications,
       "cmplsLsrExtObjects": cmplsLsrExtObjects,
       "cmplsXCExtTable": cmplsXCExtTable,
       "cmplsXCExtEntry": cmplsXCExtEntry,
       "cmplsXCExtTunnelPointer": cmplsXCExtTunnelPointer,
       "cmplsXCOppositeDirXCPtr": cmplsXCOppositeDirXCPtr,
       "cmplsLsrExtConformance": cmplsLsrExtConformance,
       "cmplsLsrExtGroups": cmplsLsrExtGroups,
       "cmplsXCExtGroup": cmplsXCExtGroup,
       "cmplsLsrExtCompliances": cmplsLsrExtCompliances,
       "cmplsLsrExtModuleFullCompliance": cmplsLsrExtModuleFullCompliance,
       "cmplsLsrExtModuleReadOnlyCompliance": cmplsLsrExtModuleReadOnlyCompliance}
)
