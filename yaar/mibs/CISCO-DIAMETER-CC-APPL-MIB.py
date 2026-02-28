# SNMP MIB module (CISCO-DIAMETER-CC-APPL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DIAMETER-CC-APPL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:47 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

ciscoDiameterCCAMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575)
)
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIB.setRevisions(
        ("2006-08-23 00:01",)
    )
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIB.setLastUpdated("200608230001Z")
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIB.setDescription("The MIB module for entities implementing the Diameter Credit Control Application, RFC 4006. Initial Cisco'ized version of the IETF draft draft-zorn-dime-diameter-cc-app-mib-00.txt.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDiameterCCAMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDiameterCCAMIBNotifs = _CiscoDiameterCCAMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 0)
)
_CiscoDiameterCCAMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDiameterCCAMIBObjects = _CiscoDiameterCCAMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1)
)
_CdccaHostCfgs_ObjectIdentity = ObjectIdentity
cdccaHostCfgs = _CdccaHostCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1)
)
_CdccaHostId_Type = SnmpAdminString
_CdccaHostId_Object = MibScalar
cdccaHostId = _CdccaHostId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1, 1),
    _CdccaHostId_Type()
)
cdccaHostId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaHostId.setStatus("current")
if mibBuilder.loadTexts:
    cdccaHostId.setDescription("The implementation identification string for the Diameter software in use on the system, for example; 'diameterd'")
_CdccaHostIpAddrTable_Object = MibTable
cdccaHostIpAddrTable = _CdccaHostIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdccaHostIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cdccaHostIpAddrTable.setDescription("The table listing the Diameter Credit Control host's IP Addresses.")
_CdccaHostIpAddrEntry_Object = MibTableRow
cdccaHostIpAddrEntry = _CdccaHostIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1, 2, 1)
)
cdccaHostIpAddrEntry.setIndexNames(
    (0, "CISCO-DIAMETER-CC-APPL-MIB", "cdccaHostIpAddrIndex"),
)
if mibBuilder.loadTexts:
    cdccaHostIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdccaHostIpAddrEntry.setDescription("A row entry representing a Diameter Credit Control host IP Address.")


class _CdccaHostIpAddrIndex_Type(Unsigned32):
    """Custom type cdccaHostIpAddrIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdccaHostIpAddrIndex_Type.__name__ = "Unsigned32"
_CdccaHostIpAddrIndex_Object = MibTableColumn
cdccaHostIpAddrIndex = _CdccaHostIpAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1, 2, 1, 1),
    _CdccaHostIpAddrIndex_Type()
)
cdccaHostIpAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdccaHostIpAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdccaHostIpAddrIndex.setDescription("A number uniquely identifying the number of IP Addresses supported by this Diameter Credit Control host.")
_CdccaHostIpAddrType_Type = InetAddressType
_CdccaHostIpAddrType_Object = MibTableColumn
cdccaHostIpAddrType = _CdccaHostIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1, 2, 1, 2),
    _CdccaHostIpAddrType_Type()
)
cdccaHostIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaHostIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdccaHostIpAddrType.setDescription("The type of internet address stored in cdccaHostIpAddress.")
_CdccaHostIpAddress_Type = InetAddress
_CdccaHostIpAddress_Object = MibTableColumn
cdccaHostIpAddress = _CdccaHostIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 1, 2, 1, 3),
    _CdccaHostIpAddress_Type()
)
cdccaHostIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaHostIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdccaHostIpAddress.setDescription("The IP-Address of the host, which is of the type specified in cdccaHostIpAddrType.")
_CdccaPeerCfgs_ObjectIdentity = ObjectIdentity
cdccaPeerCfgs = _CdccaPeerCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2)
)
_CdccaPeerTable_Object = MibTable
cdccaPeerTable = _CdccaPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cdccaPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerTable.setDescription("The table listing information regarding the discovered or configured Diameter Credit Control peers.")
_CdccaPeerEntry_Object = MibTableRow
cdccaPeerEntry = _CdccaPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1, 1)
)
cdccaPeerEntry.setIndexNames(
    (0, "CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerIndex"),
)
if mibBuilder.loadTexts:
    cdccaPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerEntry.setDescription("A row entry representing a discovered or configured Diameter Credit Control peer.")


class _CdccaPeerIndex_Type(Unsigned32):
    """Custom type cdccaPeerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdccaPeerIndex_Type.__name__ = "Unsigned32"
_CdccaPeerIndex_Object = MibTableColumn
cdccaPeerIndex = _CdccaPeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1, 1, 1),
    _CdccaPeerIndex_Type()
)
cdccaPeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdccaPeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerIndex.setDescription("An index that uniquely identifies a dcca peer. This index is assigned arbitrarily by the SNMP engine and is not saved over reloads.")
_CdccaPeerId_Type = SnmpAdminString
_CdccaPeerId_Object = MibTableColumn
cdccaPeerId = _CdccaPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1, 1, 2),
    _CdccaPeerId_Type()
)
cdccaPeerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdccaPeerId.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerId.setDescription("The server identifier for the Diameter Credit Control peer. It has to be unique and not an empty string.")


class _CdccaPeerFirmwareRevision_Type(Unsigned32):
    """Custom type cdccaPeerFirmwareRevision based on Unsigned32"""
    defaultValue = 1

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdccaPeerFirmwareRevision_Type.__name__ = "Unsigned32"
_CdccaPeerFirmwareRevision_Object = MibTableColumn
cdccaPeerFirmwareRevision = _CdccaPeerFirmwareRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1, 1, 3),
    _CdccaPeerFirmwareRevision_Type()
)
cdccaPeerFirmwareRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerFirmwareRevision.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerFirmwareRevision.setDescription("Firmware revision of peer. If no firmware revision, the revision of the Diameter Credit Control software module may be reported instead.")


class _CdccaPeerStorageType_Type(StorageType):
    """Custom type cdccaPeerStorageType based on StorageType"""
    defaultValue = 3


_CdccaPeerStorageType_Type.__name__ = "StorageType"
_CdccaPeerStorageType_Object = MibTableColumn
cdccaPeerStorageType = _CdccaPeerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1, 1, 4),
    _CdccaPeerStorageType_Type()
)
cdccaPeerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdccaPeerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdccaPeerStorageType.setDescription("The storage type for this conceptual row. None of the columnar objects is writable when the conceptual row is permanent.")
_CdccaPeerRowStatus_Type = RowStatus
_CdccaPeerRowStatus_Object = MibTableColumn
cdccaPeerRowStatus = _CdccaPeerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 1, 1, 5),
    _CdccaPeerRowStatus_Type()
)
cdccaPeerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdccaPeerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdccaPeerRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdccaPeerId has been set. cdccaPeerId may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdccaPeerRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdccaPeerRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdccaPeerRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes). If a cdccaPeerId being created via SNMP already exists in another active cdccaPeerEntry, then a newly created row cannot be made active until the original row with the with the cdccaPeerId value is destroyed. Upon reload, cdccaPeerIndex values may be changed.")
_CdccaPeerVendorTable_Object = MibTable
cdccaPeerVendorTable = _CdccaPeerVendorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cdccaPeerVendorTable.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerVendorTable.setDescription("The table listing the Vendor IDs supported by the peer.")
_CdccaPeerVendorEntry_Object = MibTableRow
cdccaPeerVendorEntry = _CdccaPeerVendorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 2, 1)
)
cdccaPeerVendorEntry.setIndexNames(
    (0, "CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerIndex"),
    (0, "CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerVendorIndex"),
)
if mibBuilder.loadTexts:
    cdccaPeerVendorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerVendorEntry.setDescription("A row entry representing a Vendor ID supported by the peer.")


class _CdccaPeerVendorIndex_Type(Unsigned32):
    """Custom type cdccaPeerVendorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdccaPeerVendorIndex_Type.__name__ = "Unsigned32"
_CdccaPeerVendorIndex_Object = MibTableColumn
cdccaPeerVendorIndex = _CdccaPeerVendorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 2, 1, 1),
    _CdccaPeerVendorIndex_Type()
)
cdccaPeerVendorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdccaPeerVendorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerVendorIndex.setDescription("A number uniquely identifying the Vendor ID supported by the peer.")
_CdccaPeerVendorId_Type = Unsigned32
_CdccaPeerVendorId_Object = MibTableColumn
cdccaPeerVendorId = _CdccaPeerVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 2, 1, 2),
    _CdccaPeerVendorId_Type()
)
cdccaPeerVendorId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdccaPeerVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerVendorId.setDescription("The active Vendor IDs used for peer connections.")


class _CdccaPeerVendorStorageType_Type(StorageType):
    """Custom type cdccaPeerVendorStorageType based on StorageType"""
    defaultValue = 3


_CdccaPeerVendorStorageType_Type.__name__ = "StorageType"
_CdccaPeerVendorStorageType_Object = MibTableColumn
cdccaPeerVendorStorageType = _CdccaPeerVendorStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 2, 1, 3),
    _CdccaPeerVendorStorageType_Type()
)
cdccaPeerVendorStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdccaPeerVendorStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerVendorStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdccaPeerVendorStorageType.setDescription("The storage type for this conceptual row. An agent implementing the table must allow adding cdccaPeerVendorId into the table. None of the columnar objects is writable when the conceptual row is permanent.")
_CdccaPeerVendorRowStatus_Type = RowStatus
_CdccaPeerVendorRowStatus_Object = MibTableColumn
cdccaPeerVendorRowStatus = _CdccaPeerVendorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 2, 2, 1, 4),
    _CdccaPeerVendorRowStatus_Type()
)
cdccaPeerVendorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdccaPeerVendorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerVendorRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdccaPeerVendorRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdccaPeerVendorId has been set. cdccaPeerVendorId may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdccaPeerVendorRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdccaPeerVendorRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdccaPeerVendorRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes). If the peer vendor id being created via SNMP already exists in another active cdccaPeerVendorEntry, then a newly created row cannot be made active until the original row with the peer vendor id value is destroyed. Upon reload, cdccaPeerVendorIndex values may be changed.")
_CdccaPeerStats_ObjectIdentity = ObjectIdentity
cdccaPeerStats = _CdccaPeerStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3)
)
_CdccaPeerStatsTable_Object = MibTable
cdccaPeerStatsTable = _CdccaPeerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cdccaPeerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsTable.setDescription("The table listing the Diameter Credit Control Peer Statistics.")
_CdccaPeerStatsEntry_Object = MibTableRow
cdccaPeerStatsEntry = _CdccaPeerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1)
)
cdccaPeerStatsEntry.setIndexNames(
    (0, "CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerIndex"),
)
if mibBuilder.loadTexts:
    cdccaPeerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsEntry.setDescription("A row entry representing a Diameter Credit Control Peer.")
_CdccaPeerStatsCCRIn_Type = Counter32
_CdccaPeerStatsCCRIn_Object = MibTableColumn
cdccaPeerStatsCCRIn = _CdccaPeerStatsCCRIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 1),
    _CdccaPeerStatsCCRIn_Type()
)
cdccaPeerStatsCCRIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCRIn.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCRIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCRIn.setDescription("Number of Diameter Credit-Control-Request (CCR) messages received, per peer.")
_CdccaPeerStatsCCROut_Type = Counter32
_CdccaPeerStatsCCROut_Object = MibTableColumn
cdccaPeerStatsCCROut = _CdccaPeerStatsCCROut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 2),
    _CdccaPeerStatsCCROut_Type()
)
cdccaPeerStatsCCROut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCROut.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCROut.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCROut.setDescription("Number of Diameter Credit-Control-Request (CCR) messages sent, per peer.")
_CdccaPeerStatsCCRDropped_Type = Counter32
_CdccaPeerStatsCCRDropped_Object = MibTableColumn
cdccaPeerStatsCCRDropped = _CdccaPeerStatsCCRDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 3),
    _CdccaPeerStatsCCRDropped_Type()
)
cdccaPeerStatsCCRDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCRDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCRDropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCRDropped.setDescription("Number of Diameter Credit-Control-Request (CCR) messages dropped, per peer.")
_CdccaPeerStatsCCAIn_Type = Counter32
_CdccaPeerStatsCCAIn_Object = MibTableColumn
cdccaPeerStatsCCAIn = _CdccaPeerStatsCCAIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 4),
    _CdccaPeerStatsCCAIn_Type()
)
cdccaPeerStatsCCAIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCAIn.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCAIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCAIn.setDescription("Number of Diameter Credit-Control-Answer (CCA) messages received, per peer.")
_CdccaPeerStatsCCAOut_Type = Counter32
_CdccaPeerStatsCCAOut_Object = MibTableColumn
cdccaPeerStatsCCAOut = _CdccaPeerStatsCCAOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 5),
    _CdccaPeerStatsCCAOut_Type()
)
cdccaPeerStatsCCAOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCAOut.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCAOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCAOut.setDescription("Number of Diameter Credit-Control-Answer (CCA) messages sent, per peer.")
_CdccaPeerStatsCCADropped_Type = Counter32
_CdccaPeerStatsCCADropped_Object = MibTableColumn
cdccaPeerStatsCCADropped = _CdccaPeerStatsCCADropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 6),
    _CdccaPeerStatsCCADropped_Type()
)
cdccaPeerStatsCCADropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCADropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCADropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsCCADropped.setDescription("Number of Diameter Credit-Control-Answer (CCA) messages dropped, per peer.")
_CdccaPeerStatsRARIn_Type = Counter32
_CdccaPeerStatsRARIn_Object = MibTableColumn
cdccaPeerStatsRARIn = _CdccaPeerStatsRARIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 7),
    _CdccaPeerStatsRARIn_Type()
)
cdccaPeerStatsRARIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsRARIn.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsRARIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsRARIn.setDescription("Number of Diameter Re-Auth-Request (RAR) messages received, per peer.")
_CdccaPeerStatsRARDropped_Type = Counter32
_CdccaPeerStatsRARDropped_Object = MibTableColumn
cdccaPeerStatsRARDropped = _CdccaPeerStatsRARDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 8),
    _CdccaPeerStatsRARDropped_Type()
)
cdccaPeerStatsRARDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsRARDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsRARDropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsRARDropped.setDescription("Number of Diameter Re-Auth-Request (RAR) messages dropped, per peer.")
_CdccaPeerStatsRAAOut_Type = Counter32
_CdccaPeerStatsRAAOut_Object = MibTableColumn
cdccaPeerStatsRAAOut = _CdccaPeerStatsRAAOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 9),
    _CdccaPeerStatsRAAOut_Type()
)
cdccaPeerStatsRAAOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsRAAOut.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsRAAOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsRAAOut.setDescription("Number of Diameter Re-Auth-Answer (RAA) messages transmitted, per peer.")
_CdccaPeerStatsRAADropped_Type = Counter32
_CdccaPeerStatsRAADropped_Object = MibTableColumn
cdccaPeerStatsRAADropped = _CdccaPeerStatsRAADropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 10),
    _CdccaPeerStatsRAADropped_Type()
)
cdccaPeerStatsRAADropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsRAADropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsRAADropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsRAADropped.setDescription("Number of Diameter Re-Auth-Answer (RAA) messages dropped, per peer.")
_CdccaPeerStatsSTROut_Type = Counter32
_CdccaPeerStatsSTROut_Object = MibTableColumn
cdccaPeerStatsSTROut = _CdccaPeerStatsSTROut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 11),
    _CdccaPeerStatsSTROut_Type()
)
cdccaPeerStatsSTROut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTROut.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTROut.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTROut.setDescription("Number of Diameter Session-Termination-Request (STR) messages transmitted, per peer.")
_CdccaPeerStatsSTRDropped_Type = Counter32
_CdccaPeerStatsSTRDropped_Object = MibTableColumn
cdccaPeerStatsSTRDropped = _CdccaPeerStatsSTRDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 12),
    _CdccaPeerStatsSTRDropped_Type()
)
cdccaPeerStatsSTRDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTRDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTRDropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTRDropped.setDescription("Number of Diameter Session-Termination-Request (STR) messages dropped, per peer.")
_CdccaPeerStatsSTAIn_Type = Counter32
_CdccaPeerStatsSTAIn_Object = MibTableColumn
cdccaPeerStatsSTAIn = _CdccaPeerStatsSTAIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 13),
    _CdccaPeerStatsSTAIn_Type()
)
cdccaPeerStatsSTAIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTAIn.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTAIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTAIn.setDescription("Number of Diameter Session-Termination-Answer (STA) messages received, per peer.")
_CdccaPeerStatsSTADropped_Type = Counter32
_CdccaPeerStatsSTADropped_Object = MibTableColumn
cdccaPeerStatsSTADropped = _CdccaPeerStatsSTADropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 14),
    _CdccaPeerStatsSTADropped_Type()
)
cdccaPeerStatsSTADropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTADropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTADropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsSTADropped.setDescription("Number of Diameter Session-Termination-Answer (STA) messages dropped, per peer.")
_CdccaPeerStatsAAROut_Type = Counter32
_CdccaPeerStatsAAROut_Object = MibTableColumn
cdccaPeerStatsAAROut = _CdccaPeerStatsAAROut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 15),
    _CdccaPeerStatsAAROut_Type()
)
cdccaPeerStatsAAROut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAROut.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAROut.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAROut.setDescription("Number of Diameter AA-Request (AAR) messages transmitted, per peer.")
_CdccaPeerStatsAARDropped_Type = Counter32
_CdccaPeerStatsAARDropped_Object = MibTableColumn
cdccaPeerStatsAARDropped = _CdccaPeerStatsAARDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 16),
    _CdccaPeerStatsAARDropped_Type()
)
cdccaPeerStatsAARDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsAARDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsAARDropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsAARDropped.setDescription("Number of Diameter AA-Request (AAR) messages dropped, per peer.")
_CdccaPeerStatsAAAIn_Type = Counter32
_CdccaPeerStatsAAAIn_Object = MibTableColumn
cdccaPeerStatsAAAIn = _CdccaPeerStatsAAAIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 17),
    _CdccaPeerStatsAAAIn_Type()
)
cdccaPeerStatsAAAIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAAIn.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAAIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAAIn.setDescription("Number of Diameter AA-Answer (AAA) messages received, per peer.")
_CdccaPeerStatsAAADropped_Type = Counter32
_CdccaPeerStatsAAADropped_Object = MibTableColumn
cdccaPeerStatsAAADropped = _CdccaPeerStatsAAADropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 18),
    _CdccaPeerStatsAAADropped_Type()
)
cdccaPeerStatsAAADropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAADropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAADropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsAAADropped.setDescription("Number of Diameter AA-Answer (AAA) messages dropped, per peer.")
_CdccaPeerStatsASRIn_Type = Counter32
_CdccaPeerStatsASRIn_Object = MibTableColumn
cdccaPeerStatsASRIn = _CdccaPeerStatsASRIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 19),
    _CdccaPeerStatsASRIn_Type()
)
cdccaPeerStatsASRIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsASRIn.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsASRIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsASRIn.setDescription("Number of Diameter Abort-Session-Request (ASR) messages received, per peer.")
_CdccaPeerStatsASRDropped_Type = Counter32
_CdccaPeerStatsASRDropped_Object = MibTableColumn
cdccaPeerStatsASRDropped = _CdccaPeerStatsASRDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 20),
    _CdccaPeerStatsASRDropped_Type()
)
cdccaPeerStatsASRDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsASRDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsASRDropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsASRDropped.setDescription("Number of Diameter Abort-Session-Request (ASR) messages dropped, per peer.")
_CdccaPeerStatsASAOut_Type = Counter32
_CdccaPeerStatsASAOut_Object = MibTableColumn
cdccaPeerStatsASAOut = _CdccaPeerStatsASAOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 21),
    _CdccaPeerStatsASAOut_Type()
)
cdccaPeerStatsASAOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsASAOut.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsASAOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsASAOut.setDescription("Number of Diameter Abort-Session-Answer (ASA) messages transmitted, per peer.")
_CdccaPeerStatsASADropped_Type = Counter32
_CdccaPeerStatsASADropped_Object = MibTableColumn
cdccaPeerStatsASADropped = _CdccaPeerStatsASADropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 1, 3, 1, 1, 22),
    _CdccaPeerStatsASADropped_Type()
)
cdccaPeerStatsASADropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdccaPeerStatsASADropped.setStatus("current")
if mibBuilder.loadTexts:
    cdccaPeerStatsASADropped.setUnits("messages")
if mibBuilder.loadTexts:
    cdccaPeerStatsASADropped.setDescription("Number of Diameter Abort-Session-Answer (ASA) messages dropped, per peer.")
_CiscoDiameterCCAMIBConform_ObjectIdentity = ObjectIdentity
ciscoDiameterCCAMIBConform = _CiscoDiameterCCAMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2)
)
_CiscoDiameterCCAMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDiameterCCAMIBCompliances = _CiscoDiameterCCAMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2, 1)
)
_CiscoDiameterCCAMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDiameterCCAMIBGroups = _CiscoDiameterCCAMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2, 2)
)

# Managed Objects groups

ciscoDiameterCCAHostCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2, 2, 1)
)
ciscoDiameterCCAHostCfgGroup.setObjects(
      *(("CISCO-DIAMETER-CC-APPL-MIB", "cdccaHostIpAddrType"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaHostIpAddress"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaHostId"))
)
if mibBuilder.loadTexts:
    ciscoDiameterCCAHostCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterCCAHostCfgGroup.setDescription("A collection of objects providing host configuration common to the server.")

ciscoDiameterCCAPeerCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2, 2, 2)
)
ciscoDiameterCCAPeerCfgGroup.setObjects(
      *(("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerId"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerVendorId"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStorageType"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerVendorStorageType"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerFirmwareRevision"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerRowStatus"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerVendorRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoDiameterCCAPeerCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterCCAPeerCfgGroup.setDescription("A collection of objects providing peer configuration common to the server.")

ciscoDiameterCCAPeerStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2, 2, 3)
)
ciscoDiameterCCAPeerStatsGroup.setObjects(
      *(("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsCCRIn"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsCCROut"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsCCRDropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsCCAIn"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsCCAOut"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsCCADropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsRARIn"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsRARDropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsRAAOut"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsRAADropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsSTROut"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsSTRDropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsSTAIn"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsSTADropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsAAROut"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsAARDropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsAAAIn"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsAAADropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsASRIn"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsASRDropped"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsASAOut"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "cdccaPeerStatsASADropped"))
)
if mibBuilder.loadTexts:
    ciscoDiameterCCAPeerStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterCCAPeerStatsGroup.setDescription("A collection of objects providing peer statistics common to the server.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoDiameterCCAMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 575, 2, 1, 1)
)
ciscoDiameterCCAMIBCompliance.setObjects(
      *(("CISCO-DIAMETER-CC-APPL-MIB", "ciscoDiameterCCAPeerStatsGroup"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "ciscoDiameterCCAHostCfgGroup"),
        ("CISCO-DIAMETER-CC-APPL-MIB", "ciscoDiameterCCAPeerCfgGroup"))
)
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiameterCCAMIBCompliance.setDescription("The compliance statement for Diameter Credit Control application entities.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DIAMETER-CC-APPL-MIB",
    **{"ciscoDiameterCCAMIB": ciscoDiameterCCAMIB,
       "ciscoDiameterCCAMIBNotifs": ciscoDiameterCCAMIBNotifs,
       "ciscoDiameterCCAMIBObjects": ciscoDiameterCCAMIBObjects,
       "cdccaHostCfgs": cdccaHostCfgs,
       "cdccaHostId": cdccaHostId,
       "cdccaHostIpAddrTable": cdccaHostIpAddrTable,
       "cdccaHostIpAddrEntry": cdccaHostIpAddrEntry,
       "cdccaHostIpAddrIndex": cdccaHostIpAddrIndex,
       "cdccaHostIpAddrType": cdccaHostIpAddrType,
       "cdccaHostIpAddress": cdccaHostIpAddress,
       "cdccaPeerCfgs": cdccaPeerCfgs,
       "cdccaPeerTable": cdccaPeerTable,
       "cdccaPeerEntry": cdccaPeerEntry,
       "cdccaPeerIndex": cdccaPeerIndex,
       "cdccaPeerId": cdccaPeerId,
       "cdccaPeerFirmwareRevision": cdccaPeerFirmwareRevision,
       "cdccaPeerStorageType": cdccaPeerStorageType,
       "cdccaPeerRowStatus": cdccaPeerRowStatus,
       "cdccaPeerVendorTable": cdccaPeerVendorTable,
       "cdccaPeerVendorEntry": cdccaPeerVendorEntry,
       "cdccaPeerVendorIndex": cdccaPeerVendorIndex,
       "cdccaPeerVendorId": cdccaPeerVendorId,
       "cdccaPeerVendorStorageType": cdccaPeerVendorStorageType,
       "cdccaPeerVendorRowStatus": cdccaPeerVendorRowStatus,
       "cdccaPeerStats": cdccaPeerStats,
       "cdccaPeerStatsTable": cdccaPeerStatsTable,
       "cdccaPeerStatsEntry": cdccaPeerStatsEntry,
       "cdccaPeerStatsCCRIn": cdccaPeerStatsCCRIn,
       "cdccaPeerStatsCCROut": cdccaPeerStatsCCROut,
       "cdccaPeerStatsCCRDropped": cdccaPeerStatsCCRDropped,
       "cdccaPeerStatsCCAIn": cdccaPeerStatsCCAIn,
       "cdccaPeerStatsCCAOut": cdccaPeerStatsCCAOut,
       "cdccaPeerStatsCCADropped": cdccaPeerStatsCCADropped,
       "cdccaPeerStatsRARIn": cdccaPeerStatsRARIn,
       "cdccaPeerStatsRARDropped": cdccaPeerStatsRARDropped,
       "cdccaPeerStatsRAAOut": cdccaPeerStatsRAAOut,
       "cdccaPeerStatsRAADropped": cdccaPeerStatsRAADropped,
       "cdccaPeerStatsSTROut": cdccaPeerStatsSTROut,
       "cdccaPeerStatsSTRDropped": cdccaPeerStatsSTRDropped,
       "cdccaPeerStatsSTAIn": cdccaPeerStatsSTAIn,
       "cdccaPeerStatsSTADropped": cdccaPeerStatsSTADropped,
       "cdccaPeerStatsAAROut": cdccaPeerStatsAAROut,
       "cdccaPeerStatsAARDropped": cdccaPeerStatsAARDropped,
       "cdccaPeerStatsAAAIn": cdccaPeerStatsAAAIn,
       "cdccaPeerStatsAAADropped": cdccaPeerStatsAAADropped,
       "cdccaPeerStatsASRIn": cdccaPeerStatsASRIn,
       "cdccaPeerStatsASRDropped": cdccaPeerStatsASRDropped,
       "cdccaPeerStatsASAOut": cdccaPeerStatsASAOut,
       "cdccaPeerStatsASADropped": cdccaPeerStatsASADropped,
       "ciscoDiameterCCAMIBConform": ciscoDiameterCCAMIBConform,
       "ciscoDiameterCCAMIBCompliances": ciscoDiameterCCAMIBCompliances,
       "ciscoDiameterCCAMIBCompliance": ciscoDiameterCCAMIBCompliance,
       "ciscoDiameterCCAMIBGroups": ciscoDiameterCCAMIBGroups,
       "ciscoDiameterCCAHostCfgGroup": ciscoDiameterCCAHostCfgGroup,
       "ciscoDiameterCCAPeerCfgGroup": ciscoDiameterCCAPeerCfgGroup,
       "ciscoDiameterCCAPeerStatsGroup": ciscoDiameterCCAPeerStatsGroup}
)
