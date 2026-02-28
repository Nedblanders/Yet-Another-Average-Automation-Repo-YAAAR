# SNMP MIB module (CISCO-ITP-GACT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-GACT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:39:41 2026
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

(cgspInstNetwork,) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspInstNetwork")

(CItpTcGlobalTitleSelectorName,
 CItpTcGtaLongAddr,
 CItpTcInstanceNumber,
 CItpTcLinksetId,
 CItpTcPointCode,
 CItpTcServiceIndicator) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcGlobalTitleSelectorName",
    "CItpTcGtaLongAddr",
    "CItpTcInstanceNumber",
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

ciscoGactMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333)
)
if mibBuilder.loadTexts:
    ciscoGactMIB.setRevisions(
        ("2003-10-01 00:00",
         "2003-03-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGactMIB.setLastUpdated("200310010000Z")
if mibBuilder.loadTexts:
    ciscoGactMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGactMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoGactMIB.setDescription("The MIB for providing information specified in ITU Q752 Monitoring and Measurements for Signalling System No. 7(SS7) Network. This information can be used to manage messages transported over SS7 Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signalling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signalling System No. 7.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CgactMIBNotifs_ObjectIdentity = ObjectIdentity
cgactMIBNotifs = _CgactMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 0)
)
_CgactMIBObjects_ObjectIdentity = ObjectIdentity
cgactMIBObjects = _CgactMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1)
)
_CgactMtp3_ObjectIdentity = ObjectIdentity
cgactMtp3 = _CgactMtp3_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1)
)
_CgactMtp3Table_Object = MibTable
cgactMtp3Table = _CgactMtp3Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cgactMtp3Table.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3Table.setReference(" GR-82-CORE 6.4.7 Special Study Measurements")
if mibBuilder.loadTexts:
    cgactMtp3Table.setDescription("This table contains information about the number of packets and bytes at the MTP3 transport layer. The information collected from both directions(send and receive). The information is broken down by linkset, Destination Point Code (DPC), Originating Point Code (OPC) and Signalling Indicator (SI). This provides the lowest granularity required by Q752 and allows network management stations to calculate the required fields in Q752.")
_CgactMtp3TableEntry_Object = MibTableRow
cgactMtp3TableEntry = _CgactMtp3TableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1)
)
cgactMtp3TableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GACT-MIB", "cgactMtp3TableId"),
    (0, "CISCO-ITP-GACT-MIB", "cgactMtp3LinksetName"),
    (0, "CISCO-ITP-GACT-MIB", "cgactMtp3Dpc"),
    (0, "CISCO-ITP-GACT-MIB", "cgactMtp3Opc"),
    (0, "CISCO-ITP-GACT-MIB", "cgactMtp3SI"),
)
if mibBuilder.loadTexts:
    cgactMtp3TableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3TableEntry.setDescription("A list of MTP3 accounting objects. Objects are created in this table as traffic is received and processed. ")


class _CgactMtp3TableId_Type(Integer32):
    """Custom type cgactMtp3TableId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("passed", 1),
          ("violation", 2),
          ("unroutable", 3))
    )


_CgactMtp3TableId_Type.__name__ = "Integer32"
_CgactMtp3TableId_Object = MibTableColumn
cgactMtp3TableId = _CgactMtp3TableId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 1),
    _CgactMtp3TableId_Type()
)
cgactMtp3TableId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactMtp3TableId.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3TableId.setDescription("The accounting table identifier. 'passed' : signifies that this table instance represents statistics for packets that matched an Access Control List (ACL) in the linkset's inbound ACL and in the outbound ACL. 'violation' : signifies that this table instance represents statistics for packets that did not match an ACL in the linkset's inbound ACL and in the outbound ACL. 'unroutable' : packets that pass access list verification but can not be sent to destination point code. This could be caused by incorrect or missing route statements or inaccessible destination.")
_CgactMtp3LinksetName_Type = CItpTcLinksetId
_CgactMtp3LinksetName_Object = MibTableColumn
cgactMtp3LinksetName = _CgactMtp3LinksetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 2),
    _CgactMtp3LinksetName_Type()
)
cgactMtp3LinksetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactMtp3LinksetName.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3LinksetName.setDescription("The name of the linkset.")
_CgactMtp3Dpc_Type = CItpTcPointCode
_CgactMtp3Dpc_Object = MibTableColumn
cgactMtp3Dpc = _CgactMtp3Dpc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 3),
    _CgactMtp3Dpc_Type()
)
cgactMtp3Dpc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactMtp3Dpc.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3Dpc.setDescription("The destination point code.")
_CgactMtp3Opc_Type = CItpTcPointCode
_CgactMtp3Opc_Object = MibTableColumn
cgactMtp3Opc = _CgactMtp3Opc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 4),
    _CgactMtp3Opc_Type()
)
cgactMtp3Opc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactMtp3Opc.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3Opc.setDescription("The origin point code.")
_CgactMtp3SI_Type = CItpTcServiceIndicator
_CgactMtp3SI_Object = MibTableColumn
cgactMtp3SI = _CgactMtp3SI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 5),
    _CgactMtp3SI_Type()
)
cgactMtp3SI.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactMtp3SI.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3SI.setDescription("The service indicator.")
_CgactMtp3InPackets_Type = Counter32
_CgactMtp3InPackets_Object = MibTableColumn
cgactMtp3InPackets = _CgactMtp3InPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 6),
    _CgactMtp3InPackets_Type()
)
cgactMtp3InPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactMtp3InPackets.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3InPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cgactMtp3InPackets.setDescription("The accumulated number of packets that have been received by this linkset, DPC and OPC combination since system startup.")
_CgactMtp3OutPackets_Type = Counter32
_CgactMtp3OutPackets_Object = MibTableColumn
cgactMtp3OutPackets = _CgactMtp3OutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 7),
    _CgactMtp3OutPackets_Type()
)
cgactMtp3OutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactMtp3OutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3OutPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cgactMtp3OutPackets.setDescription("The accumulated number of packets that have been sent using this linkset, DPC and OPC combination since system startup.")
_CgactMtp3InOctets_Type = Counter32
_CgactMtp3InOctets_Object = MibTableColumn
cgactMtp3InOctets = _CgactMtp3InOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 8),
    _CgactMtp3InOctets_Type()
)
cgactMtp3InOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactMtp3InOctets.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3InOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cgactMtp3InOctets.setDescription("The accumulated number of bytes that have been received using this linkset, DPC and OPC combination since system startup.")
_CgactMtp3OutOctets_Type = Counter32
_CgactMtp3OutOctets_Object = MibTableColumn
cgactMtp3OutOctets = _CgactMtp3OutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 1, 1, 1, 9),
    _CgactMtp3OutOctets_Type()
)
cgactMtp3OutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactMtp3OutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cgactMtp3OutOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cgactMtp3OutOctets.setDescription("The accumulated number of bytes that have been sent using this linkset, DPC and OPC combination since system startup.")
_CgactGtt_ObjectIdentity = ObjectIdentity
cgactGtt = _CgactGtt_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2)
)
_CgactGttTable_Object = MibTable
cgactGttTable = _CgactGttTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cgactGttTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttTable.setDescription("This table has been deprecated and replaced with cgactGtt2Table table. This table contains information about the number of packets and octets required for global title translation.")
_CgactGttTableEntry_Object = MibTableRow
cgactGttTableEntry = _CgactGttTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1)
)
cgactGttTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGttLinksetName"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGttSelectorName"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGttGta"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGttTranslatedPc"),
)
if mibBuilder.loadTexts:
    cgactGttTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttTableEntry.setDescription("This table has been deprecated and replaced with cgactGtt2Table table. A list of Global Title Translation accounting objects. Objects are created in this table when MTP3 packets are received requiring global title translation. ")
_CgactGttLinksetName_Type = CItpTcLinksetId
_CgactGttLinksetName_Object = MibTableColumn
cgactGttLinksetName = _CgactGttLinksetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1, 1),
    _CgactGttLinksetName_Type()
)
cgactGttLinksetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGttLinksetName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttLinksetName.setDescription("The name of the linkset.")
_CgactGttSelectorName_Type = CItpTcGlobalTitleSelectorName
_CgactGttSelectorName_Object = MibTableColumn
cgactGttSelectorName = _CgactGttSelectorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1, 2),
    _CgactGttSelectorName_Type()
)
cgactGttSelectorName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGttSelectorName.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttSelectorName.setDescription("The Global Title Selector Name.")
_CgactGttGta_Type = CItpTcGtaLongAddr
_CgactGttGta_Object = MibTableColumn
cgactGttGta = _CgactGttGta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1, 3),
    _CgactGttGta_Type()
)
cgactGttGta.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGttGta.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttGta.setDescription("The Global Title Address.")
_CgactGttTranslatedPc_Type = CItpTcPointCode
_CgactGttTranslatedPc_Object = MibTableColumn
cgactGttTranslatedPc = _CgactGttTranslatedPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1, 4),
    _CgactGttTranslatedPc_Type()
)
cgactGttTranslatedPc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGttTranslatedPc.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttTranslatedPc.setDescription("The translated point code.")
_CgactGttPackets_Type = Counter32
_CgactGttPackets_Object = MibTableColumn
cgactGttPackets = _CgactGttPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1, 5),
    _CgactGttPackets_Type()
)
cgactGttPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactGttPackets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cgactGttPackets.setDescription("The accumulated number of packets received by this signalling point requiring global title translation since system startup.")
_CgactGttOctets_Type = Counter32
_CgactGttOctets_Object = MibTableColumn
cgactGttOctets = _CgactGttOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 1, 1, 6),
    _CgactGttOctets_Type()
)
cgactGttOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactGttOctets.setStatus("deprecated")
if mibBuilder.loadTexts:
    cgactGttOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cgactGttOctets.setDescription("The accumulated number of bytes received by this signalling point requiring global title translation since system startup.")
_CgactGtt2Table_Object = MibTable
cgactGtt2Table = _CgactGtt2Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cgactGtt2Table.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2Table.setDescription("This table contains information about the number of packets and octets required for global title translation.")
_CgactGtt2TableEntry_Object = MibTableRow
cgactGtt2TableEntry = _CgactGtt2TableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1)
)
cgactGtt2TableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGtt2LinksetName"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGtt2SelectorName"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGtt2Gta"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGtt2TranslatedInstNumber"),
    (0, "CISCO-ITP-GACT-MIB", "cgactGtt2TranslatedPc"),
)
if mibBuilder.loadTexts:
    cgactGtt2TableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2TableEntry.setDescription("A list of Global Title Translation accounting objects. Objects are created in this table when MTP3 packets are received requiring global title translation. ")
_CgactGtt2LinksetName_Type = CItpTcLinksetId
_CgactGtt2LinksetName_Object = MibTableColumn
cgactGtt2LinksetName = _CgactGtt2LinksetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 1),
    _CgactGtt2LinksetName_Type()
)
cgactGtt2LinksetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGtt2LinksetName.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2LinksetName.setDescription("The name of the linkset.")
_CgactGtt2SelectorName_Type = CItpTcGlobalTitleSelectorName
_CgactGtt2SelectorName_Object = MibTableColumn
cgactGtt2SelectorName = _CgactGtt2SelectorName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 2),
    _CgactGtt2SelectorName_Type()
)
cgactGtt2SelectorName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGtt2SelectorName.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2SelectorName.setDescription("The Global Title Selector Name.")
_CgactGtt2Gta_Type = CItpTcGtaLongAddr
_CgactGtt2Gta_Object = MibTableColumn
cgactGtt2Gta = _CgactGtt2Gta_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 3),
    _CgactGtt2Gta_Type()
)
cgactGtt2Gta.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGtt2Gta.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2Gta.setDescription("The Global Title Address.")
_CgactGtt2TranslatedInstNumber_Type = CItpTcInstanceNumber
_CgactGtt2TranslatedInstNumber_Object = MibTableColumn
cgactGtt2TranslatedInstNumber = _CgactGtt2TranslatedInstNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 4),
    _CgactGtt2TranslatedInstNumber_Type()
)
cgactGtt2TranslatedInstNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGtt2TranslatedInstNumber.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2TranslatedInstNumber.setDescription("The instance number used to define in which network the translated point-code resides.")
_CgactGtt2TranslatedPc_Type = CItpTcPointCode
_CgactGtt2TranslatedPc_Object = MibTableColumn
cgactGtt2TranslatedPc = _CgactGtt2TranslatedPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 5),
    _CgactGtt2TranslatedPc_Type()
)
cgactGtt2TranslatedPc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgactGtt2TranslatedPc.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2TranslatedPc.setDescription("The translated point code.")
_CgactGtt2Packets_Type = Counter32
_CgactGtt2Packets_Object = MibTableColumn
cgactGtt2Packets = _CgactGtt2Packets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 6),
    _CgactGtt2Packets_Type()
)
cgactGtt2Packets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactGtt2Packets.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2Packets.setUnits("packets")
if mibBuilder.loadTexts:
    cgactGtt2Packets.setDescription("The accumulated number of packets received by this signalling point requiring global title translation since system startup.")
_CgactGtt2Octets_Type = Counter32
_CgactGtt2Octets_Object = MibTableColumn
cgactGtt2Octets = _CgactGtt2Octets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 1, 2, 2, 1, 7),
    _CgactGtt2Octets_Type()
)
cgactGtt2Octets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgactGtt2Octets.setStatus("current")
if mibBuilder.loadTexts:
    cgactGtt2Octets.setUnits("octets")
if mibBuilder.loadTexts:
    cgactGtt2Octets.setDescription("The accumulated number of bytes received by this signalling point requiring global title translation since system startup.")
_CgactMIBConform_ObjectIdentity = ObjectIdentity
cgactMIBConform = _CgactMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2)
)
_CiscoGactMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGactMIBCompliances = _CiscoGactMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 1)
)
_CiscoGactMIBGroups_ObjectIdentity = ObjectIdentity
ciscoGactMIBGroups = _CiscoGactMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 2)
)

# Managed Objects groups

ciscoGactMtp3Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 2, 1)
)
ciscoGactMtp3Group.setObjects(
      *(("CISCO-ITP-GACT-MIB", "cgactMtp3InPackets"),
        ("CISCO-ITP-GACT-MIB", "cgactMtp3OutPackets"),
        ("CISCO-ITP-GACT-MIB", "cgactMtp3InOctets"),
        ("CISCO-ITP-GACT-MIB", "cgactMtp3OutOctets"))
)
if mibBuilder.loadTexts:
    ciscoGactMtp3Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGactMtp3Group.setDescription("A collection of objects providing MTP3 accounting feature.")

ciscoGactGttGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 2, 2)
)
ciscoGactGttGroup.setObjects(
      *(("CISCO-ITP-GACT-MIB", "cgactGttPackets"),
        ("CISCO-ITP-GACT-MIB", "cgactGttOctets"))
)
if mibBuilder.loadTexts:
    ciscoGactGttGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoGactGttGroup.setDescription("A collection of objects providing Global Title Translation accounting feature.")

ciscoGactGttGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 2, 3)
)
ciscoGactGttGroupRev1.setObjects(
      *(("CISCO-ITP-GACT-MIB", "cgactGtt2Packets"),
        ("CISCO-ITP-GACT-MIB", "cgactGtt2Octets"))
)
if mibBuilder.loadTexts:
    ciscoGactGttGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGactGttGroupRev1.setDescription("A collection of objects providing Global Title Translation accounting feature.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoGactMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 1, 1)
)
ciscoGactMIBCompliance.setObjects(
      *(("CISCO-ITP-GACT-MIB", "ciscoGactMtp3Group"),
        ("CISCO-ITP-GACT-MIB", "ciscoGactGttGroup"))
)
if mibBuilder.loadTexts:
    ciscoGactMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGactMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco SP MIB")

ciscoGactMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 333, 2, 1, 2)
)
ciscoGactMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-GACT-MIB", "ciscoGactMtp3Group"),
        ("CISCO-ITP-GACT-MIB", "ciscoGactGttGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoGactMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGactMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco SP MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-GACT-MIB",
    **{"ciscoGactMIB": ciscoGactMIB,
       "cgactMIBNotifs": cgactMIBNotifs,
       "cgactMIBObjects": cgactMIBObjects,
       "cgactMtp3": cgactMtp3,
       "cgactMtp3Table": cgactMtp3Table,
       "cgactMtp3TableEntry": cgactMtp3TableEntry,
       "cgactMtp3TableId": cgactMtp3TableId,
       "cgactMtp3LinksetName": cgactMtp3LinksetName,
       "cgactMtp3Dpc": cgactMtp3Dpc,
       "cgactMtp3Opc": cgactMtp3Opc,
       "cgactMtp3SI": cgactMtp3SI,
       "cgactMtp3InPackets": cgactMtp3InPackets,
       "cgactMtp3OutPackets": cgactMtp3OutPackets,
       "cgactMtp3InOctets": cgactMtp3InOctets,
       "cgactMtp3OutOctets": cgactMtp3OutOctets,
       "cgactGtt": cgactGtt,
       "cgactGttTable": cgactGttTable,
       "cgactGttTableEntry": cgactGttTableEntry,
       "cgactGttLinksetName": cgactGttLinksetName,
       "cgactGttSelectorName": cgactGttSelectorName,
       "cgactGttGta": cgactGttGta,
       "cgactGttTranslatedPc": cgactGttTranslatedPc,
       "cgactGttPackets": cgactGttPackets,
       "cgactGttOctets": cgactGttOctets,
       "cgactGtt2Table": cgactGtt2Table,
       "cgactGtt2TableEntry": cgactGtt2TableEntry,
       "cgactGtt2LinksetName": cgactGtt2LinksetName,
       "cgactGtt2SelectorName": cgactGtt2SelectorName,
       "cgactGtt2Gta": cgactGtt2Gta,
       "cgactGtt2TranslatedInstNumber": cgactGtt2TranslatedInstNumber,
       "cgactGtt2TranslatedPc": cgactGtt2TranslatedPc,
       "cgactGtt2Packets": cgactGtt2Packets,
       "cgactGtt2Octets": cgactGtt2Octets,
       "cgactMIBConform": cgactMIBConform,
       "ciscoGactMIBCompliances": ciscoGactMIBCompliances,
       "ciscoGactMIBCompliance": ciscoGactMIBCompliance,
       "ciscoGactMIBComplianceRev1": ciscoGactMIBComplianceRev1,
       "ciscoGactMIBGroups": ciscoGactMIBGroups,
       "ciscoGactMtp3Group": ciscoGactMtp3Group,
       "ciscoGactGttGroup": ciscoGactGttGroup,
       "ciscoGactGttGroupRev1": ciscoGactGttGroupRev1}
)
