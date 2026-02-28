# SNMP MIB module (CISCO-ITP-ACT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-ACT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:14 2026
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

(CItpTcGlobalTitleSelectorName,
 CItpTcGtaAddr,
 CItpTcLinksetId,
 CItpTcPointCode,
 CItpTcServiceIndicator) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcGlobalTitleSelectorName",
    "CItpTcGtaAddr",
    "CItpTcLinksetId",
    "CItpTcPointCode",
    "CItpTcServiceIndicator")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoItpActMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230)
)
if mibBuilder.loadTexts:
    ciscoItpActMIB.setRevisions(
        ("2002-12-18 00:00",
         "2001-09-26 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpActMIB.setLastUpdated("200212180000Z")
if mibBuilder.loadTexts:
    ciscoItpActMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpActMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpActMIB.setDescription("The MIB for providing information specified in ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network. This information can be used to manage messages transported over SS7 Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signaling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CItpActMIBNotifs_ObjectIdentity = ObjectIdentity
cItpActMIBNotifs = _CItpActMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 0)
)
_CItpActMIBObjects_ObjectIdentity = ObjectIdentity
cItpActMIBObjects = _CItpActMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1)
)
_CItpActMtp3_ObjectIdentity = ObjectIdentity
cItpActMtp3 = _CItpActMtp3_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1)
)
_CItpActMtp3Table_Object = MibTable
cItpActMtp3Table = _CItpActMtp3Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cItpActMtp3Table.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3Table.setDescription("This table contains information about the number of packets and bytes at the MTP3 layer. The information collected from both directions(send and receive). The information is broken down by linkset, Destination Point Code (DPC), Originating Point Code (OPC) and Signalling Indicator (SI). This provides the lowest granularity required by Q752 and allows network management stations to calculate the required fields in Q752.")
_CItpActMtp3TableEntry_Object = MibTableRow
cItpActMtp3TableEntry = _CItpActMtp3TableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1)
)
cItpActMtp3TableEntry.setIndexNames(
    (0, "CISCO-ITP-ACT-MIB", "cItpActMtp3TableId"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActMtp3LinksetName"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActMtp3Dpc"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActMtp3Opc"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActMtp3SI"),
)
if mibBuilder.loadTexts:
    cItpActMtp3TableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3TableEntry.setDescription("A list of MTP3 accounting objects.")


class _CItpActMtp3TableId_Type(Integer32):
    """Custom type cItpActMtp3TableId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("passed", 1),
          ("violation", 2))
    )


_CItpActMtp3TableId_Type.__name__ = "Integer32"
_CItpActMtp3TableId_Object = MibTableColumn
cItpActMtp3TableId = _CItpActMtp3TableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 1),
    _CItpActMtp3TableId_Type()
)
cItpActMtp3TableId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActMtp3TableId.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3TableId.setDescription("The accounting table identifier. 'passed' : signifies that this table instance represents statistics for packets that matched an Access Control List (ACL) in the linkset's inbound ACL and in the outbound ACL. 'violation' : signifies that this table instance represents statistics for packets that did not match an ACL in the linkset's inbound ACL and in the outbound ACL.")
_CItpActMtp3LinksetName_Type = CItpTcLinksetId
_CItpActMtp3LinksetName_Object = MibTableColumn
cItpActMtp3LinksetName = _CItpActMtp3LinksetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 2),
    _CItpActMtp3LinksetName_Type()
)
cItpActMtp3LinksetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActMtp3LinksetName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3LinksetName.setDescription("The name of the linkset.")
_CItpActMtp3Dpc_Type = CItpTcPointCode
_CItpActMtp3Dpc_Object = MibTableColumn
cItpActMtp3Dpc = _CItpActMtp3Dpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 3),
    _CItpActMtp3Dpc_Type()
)
cItpActMtp3Dpc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActMtp3Dpc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3Dpc.setDescription("The destination point code.")
_CItpActMtp3Opc_Type = CItpTcPointCode
_CItpActMtp3Opc_Object = MibTableColumn
cItpActMtp3Opc = _CItpActMtp3Opc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 4),
    _CItpActMtp3Opc_Type()
)
cItpActMtp3Opc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActMtp3Opc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3Opc.setDescription("The origin point code.")
_CItpActMtp3SI_Type = CItpTcServiceIndicator
_CItpActMtp3SI_Object = MibTableColumn
cItpActMtp3SI = _CItpActMtp3SI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 5),
    _CItpActMtp3SI_Type()
)
cItpActMtp3SI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActMtp3SI.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3SI.setDescription("The service indicator.")
_CItpActMtp3RcvdPackets_Type = Counter32
_CItpActMtp3RcvdPackets_Object = MibTableColumn
cItpActMtp3RcvdPackets = _CItpActMtp3RcvdPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 6),
    _CItpActMtp3RcvdPackets_Type()
)
cItpActMtp3RcvdPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpActMtp3RcvdPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3RcvdPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cItpActMtp3RcvdPackets.setDescription("Sum of all received packets for this linkset, DPC and OPC combination.")
_CItpActMtp3SentPackets_Type = Counter32
_CItpActMtp3SentPackets_Object = MibTableColumn
cItpActMtp3SentPackets = _CItpActMtp3SentPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 7),
    _CItpActMtp3SentPackets_Type()
)
cItpActMtp3SentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpActMtp3SentPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3SentPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cItpActMtp3SentPackets.setDescription("Sum of all transmitted packets for this linkset, DPC and OPC combination.")
_CItpActMtp3RcvdBytes_Type = Counter32
_CItpActMtp3RcvdBytes_Object = MibTableColumn
cItpActMtp3RcvdBytes = _CItpActMtp3RcvdBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 8),
    _CItpActMtp3RcvdBytes_Type()
)
cItpActMtp3RcvdBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpActMtp3RcvdBytes.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3RcvdBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cItpActMtp3RcvdBytes.setDescription("Sum of all received bytes for this linkset, DPC and OPC combination.")
_CItpActMtp3SentBytes_Type = Counter32
_CItpActMtp3SentBytes_Object = MibTableColumn
cItpActMtp3SentBytes = _CItpActMtp3SentBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 1, 1, 1, 9),
    _CItpActMtp3SentBytes_Type()
)
cItpActMtp3SentBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpActMtp3SentBytes.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3SentBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cItpActMtp3SentBytes.setDescription("Sum of all transmitted bytes for this linkset, DPC and OPC combination.")
_CItpActGtt_ObjectIdentity = ObjectIdentity
cItpActGtt = _CItpActGtt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2)
)
_CItpActGttTable_Object = MibTable
cItpActGttTable = _CItpActGttTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cItpActGttTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttTable.setDescription("This table contains information about the number of packets and bytes required for global title translation.")
_CItpActGttTableEntry_Object = MibTableRow
cItpActGttTableEntry = _CItpActGttTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1)
)
cItpActGttTableEntry.setIndexNames(
    (0, "CISCO-ITP-ACT-MIB", "cItpActGttLinksetName"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActGttSelectorName"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActGttGta"),
    (0, "CISCO-ITP-ACT-MIB", "cItpActGttTranslatedPc"),
)
if mibBuilder.loadTexts:
    cItpActGttTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttTableEntry.setDescription("A list of Gtt accounting objects.")
_CItpActGttLinksetName_Type = CItpTcLinksetId
_CItpActGttLinksetName_Object = MibTableColumn
cItpActGttLinksetName = _CItpActGttLinksetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1, 1),
    _CItpActGttLinksetName_Type()
)
cItpActGttLinksetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActGttLinksetName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttLinksetName.setDescription("The name of the linkset.")
_CItpActGttSelectorName_Type = CItpTcGlobalTitleSelectorName
_CItpActGttSelectorName_Object = MibTableColumn
cItpActGttSelectorName = _CItpActGttSelectorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1, 2),
    _CItpActGttSelectorName_Type()
)
cItpActGttSelectorName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActGttSelectorName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttSelectorName.setDescription("The Global Title Selector Name.")
_CItpActGttGta_Type = CItpTcGtaAddr
_CItpActGttGta_Object = MibTableColumn
cItpActGttGta = _CItpActGttGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1, 3),
    _CItpActGttGta_Type()
)
cItpActGttGta.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActGttGta.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttGta.setDescription("The Global Title Address.")
_CItpActGttTranslatedPc_Type = CItpTcPointCode
_CItpActGttTranslatedPc_Object = MibTableColumn
cItpActGttTranslatedPc = _CItpActGttTranslatedPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1, 4),
    _CItpActGttTranslatedPc_Type()
)
cItpActGttTranslatedPc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpActGttTranslatedPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttTranslatedPc.setDescription("The translated point code.")
_CItpActGttPackets_Type = Counter32
_CItpActGttPackets_Object = MibTableColumn
cItpActGttPackets = _CItpActGttPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1, 5),
    _CItpActGttPackets_Type()
)
cItpActGttPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpActGttPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttPackets.setUnits("bytes")
if mibBuilder.loadTexts:
    cItpActGttPackets.setDescription("Number of packets performing Global Title Translation.")
_CItpActGttBytes_Type = Counter32
_CItpActGttBytes_Object = MibTableColumn
cItpActGttBytes = _CItpActGttBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 1, 2, 1, 1, 6),
    _CItpActGttBytes_Type()
)
cItpActGttBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpActGttBytes.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttBytes.setUnits("bytes")
if mibBuilder.loadTexts:
    cItpActGttBytes.setDescription("Count of bytes received that required Global Title Translation.")
_CItpActMIBConformance_ObjectIdentity = ObjectIdentity
cItpActMIBConformance = _CItpActMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 2)
)
_CItpActMIBCompliances_ObjectIdentity = ObjectIdentity
cItpActMIBCompliances = _CItpActMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 2, 1)
)
_CItpActMIBGroups_ObjectIdentity = ObjectIdentity
cItpActMIBGroups = _CItpActMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 2, 2)
)

# Managed Objects groups

cItpActMtp3Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 2, 2, 1)
)
cItpActMtp3Group.setObjects(
      *(("CISCO-ITP-ACT-MIB", "cItpActMtp3RcvdPackets"),
        ("CISCO-ITP-ACT-MIB", "cItpActMtp3SentPackets"),
        ("CISCO-ITP-ACT-MIB", "cItpActMtp3RcvdBytes"),
        ("CISCO-ITP-ACT-MIB", "cItpActMtp3SentBytes"))
)
if mibBuilder.loadTexts:
    cItpActMtp3Group.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActMtp3Group.setDescription("Accounting for MTP3 objects.")

cItpActGttGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 2, 2, 2)
)
cItpActGttGroup.setObjects(
      *(("CISCO-ITP-ACT-MIB", "cItpActGttPackets"),
        ("CISCO-ITP-ACT-MIB", "cItpActGttBytes"))
)
if mibBuilder.loadTexts:
    cItpActGttGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cItpActGttGroup.setDescription("Accounting for Global Title Translation.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cItpActMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 230, 2, 1, 1)
)
cItpActMIBCompliance.setObjects(
      *(("CISCO-ITP-ACT-MIB", "cItpActMtp3Group"),
        ("CISCO-ITP-ACT-MIB", "cItpActGttGroup"))
)
if mibBuilder.loadTexts:
    cItpActMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cItpActMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SP MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-ACT-MIB",
    **{"ciscoItpActMIB": ciscoItpActMIB,
       "cItpActMIBNotifs": cItpActMIBNotifs,
       "cItpActMIBObjects": cItpActMIBObjects,
       "cItpActMtp3": cItpActMtp3,
       "cItpActMtp3Table": cItpActMtp3Table,
       "cItpActMtp3TableEntry": cItpActMtp3TableEntry,
       "cItpActMtp3TableId": cItpActMtp3TableId,
       "cItpActMtp3LinksetName": cItpActMtp3LinksetName,
       "cItpActMtp3Dpc": cItpActMtp3Dpc,
       "cItpActMtp3Opc": cItpActMtp3Opc,
       "cItpActMtp3SI": cItpActMtp3SI,
       "cItpActMtp3RcvdPackets": cItpActMtp3RcvdPackets,
       "cItpActMtp3SentPackets": cItpActMtp3SentPackets,
       "cItpActMtp3RcvdBytes": cItpActMtp3RcvdBytes,
       "cItpActMtp3SentBytes": cItpActMtp3SentBytes,
       "cItpActGtt": cItpActGtt,
       "cItpActGttTable": cItpActGttTable,
       "cItpActGttTableEntry": cItpActGttTableEntry,
       "cItpActGttLinksetName": cItpActGttLinksetName,
       "cItpActGttSelectorName": cItpActGttSelectorName,
       "cItpActGttGta": cItpActGttGta,
       "cItpActGttTranslatedPc": cItpActGttTranslatedPc,
       "cItpActGttPackets": cItpActGttPackets,
       "cItpActGttBytes": cItpActGttBytes,
       "cItpActMIBConformance": cItpActMIBConformance,
       "cItpActMIBCompliances": cItpActMIBCompliances,
       "cItpActMIBCompliance": cItpActMIBCompliance,
       "cItpActMIBGroups": cItpActMIBGroups,
       "cItpActMtp3Group": cItpActMtp3Group,
       "cItpActGttGroup": cItpActGttGroup}
)
