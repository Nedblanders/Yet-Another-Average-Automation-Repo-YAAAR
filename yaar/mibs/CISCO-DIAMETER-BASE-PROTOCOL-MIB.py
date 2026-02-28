# SNMP MIB module (CISCO-DIAMETER-BASE-PROTOCOL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DIAMETER-BASE-PROTOCOL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:44 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoDiameterBasePMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133)
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIB.setRevisions(
        ("2006-08-24 00:01",)
    )
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIB.setLastUpdated("200608240001Z")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-aaa@cisco.com")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIB.setDescription("The MIB module for entities implementing the Diameter Base Protocol. Initial Cisco'ized version of the IETF draft draft-zorn-dime-diameter-base-protocol-mib-00.txt.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoDiameterBasePMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoDiameterBasePMIBNotifs = _CiscoDiameterBasePMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 0)
)
_CiscoDiameterBasePMIBObjects_ObjectIdentity = ObjectIdentity
ciscoDiameterBasePMIBObjects = _CiscoDiameterBasePMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1)
)
_CdbpLocalCfgs_ObjectIdentity = ObjectIdentity
cdbpLocalCfgs = _CdbpLocalCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1)
)
_CdbpLocalId_Type = SnmpAdminString
_CdbpLocalId_Object = MibScalar
cdbpLocalId = _CdbpLocalId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 1),
    _CdbpLocalId_Type()
)
cdbpLocalId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalId.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalId.setDescription("The implementation identification string for the Diameter software in use on the system, for example; 'diameterd'")
_CdbpLocalIpAddrTable_Object = MibTable
cdbpLocalIpAddrTable = _CdbpLocalIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cdbpLocalIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalIpAddrTable.setDescription("The table listing the Diameter local host's IP Addresses.")
_CdbpLocalIpAddrEntry_Object = MibTableRow
cdbpLocalIpAddrEntry = _CdbpLocalIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 2, 1)
)
cdbpLocalIpAddrEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalIpAddrIndex"),
)
if mibBuilder.loadTexts:
    cdbpLocalIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalIpAddrEntry.setDescription("A row entry representing a Diameter local host IP Address.")


class _CdbpLocalIpAddrIndex_Type(Unsigned32):
    """Custom type cdbpLocalIpAddrIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpLocalIpAddrIndex_Type.__name__ = "Unsigned32"
_CdbpLocalIpAddrIndex_Object = MibTableColumn
cdbpLocalIpAddrIndex = _CdbpLocalIpAddrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 2, 1, 1),
    _CdbpLocalIpAddrIndex_Type()
)
cdbpLocalIpAddrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpLocalIpAddrIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalIpAddrIndex.setDescription("A number uniquely identifying the number of IP Addresses supported by this Diameter host.")
_CdbpLocalIpAddrType_Type = InetAddressType
_CdbpLocalIpAddrType_Object = MibTableColumn
cdbpLocalIpAddrType = _CdbpLocalIpAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 2, 1, 2),
    _CdbpLocalIpAddrType_Type()
)
cdbpLocalIpAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalIpAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalIpAddrType.setDescription("The type of internet address stored in cdbpLocalIpAddress.")
_CdbpLocalIpAddress_Type = InetAddress
_CdbpLocalIpAddress_Object = MibTableColumn
cdbpLocalIpAddress = _CdbpLocalIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 2, 1, 3),
    _CdbpLocalIpAddress_Type()
)
cdbpLocalIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalIpAddress.setDescription("The IP-Address of the host, which is of the type specified in cdbpLocalIpAddrType.")


class _CdbpLocalTcpListenPort_Type(Unsigned32):
    """Custom type cdbpLocalTcpListenPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CdbpLocalTcpListenPort_Type.__name__ = "Unsigned32"
_CdbpLocalTcpListenPort_Object = MibScalar
cdbpLocalTcpListenPort = _CdbpLocalTcpListenPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 3),
    _CdbpLocalTcpListenPort_Type()
)
cdbpLocalTcpListenPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalTcpListenPort.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalTcpListenPort.setDescription("This object represents Diameter TCP 'listen' port.")


class _CdbpLocalSctpListenPort_Type(Unsigned32):
    """Custom type cdbpLocalSctpListenPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CdbpLocalSctpListenPort_Type.__name__ = "Unsigned32"
_CdbpLocalSctpListenPort_Object = MibScalar
cdbpLocalSctpListenPort = _CdbpLocalSctpListenPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 4),
    _CdbpLocalSctpListenPort_Type()
)
cdbpLocalSctpListenPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalSctpListenPort.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalSctpListenPort.setDescription("This object represents Diameter SCTP 'listen' port.")


class _CdbpLocalOriginHost_Type(SnmpAdminString):
    """Custom type cdbpLocalOriginHost based on SnmpAdminString"""
    defaultValue = OctetString("")


_CdbpLocalOriginHost_Type.__name__ = "SnmpAdminString"
_CdbpLocalOriginHost_Object = MibScalar
cdbpLocalOriginHost = _CdbpLocalOriginHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 5),
    _CdbpLocalOriginHost_Type()
)
cdbpLocalOriginHost.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdbpLocalOriginHost.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalOriginHost.setDescription("This object represents the Local Origin Host.")


class _CdbpLocalRealm_Type(SnmpAdminString):
    """Custom type cdbpLocalRealm based on SnmpAdminString"""
    defaultValue = OctetString("")


_CdbpLocalRealm_Type.__name__ = "SnmpAdminString"
_CdbpLocalRealm_Object = MibScalar
cdbpLocalRealm = _CdbpLocalRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 6),
    _CdbpLocalRealm_Type()
)
cdbpLocalRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalRealm.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalRealm.setDescription("This object represents the Local Realm Name.")


class _CdbpRedundancyEnabled_Type(TruthValue):
    """Custom type cdbpRedundancyEnabled based on TruthValue"""
    defaultValue = 2


_CdbpRedundancyEnabled_Type.__name__ = "TruthValue"
_CdbpRedundancyEnabled_Object = MibScalar
cdbpRedundancyEnabled = _CdbpRedundancyEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 7),
    _CdbpRedundancyEnabled_Type()
)
cdbpRedundancyEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdbpRedundancyEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRedundancyEnabled.setDescription("This parameter indicates if cisco redundancy has been enabled, it is enabled if set to true and disabled if set to false.")


class _CdbpRedundancyInfraState_Type(Integer32):
    """Custom type cdbpRedundancyInfraState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14)
        )
    )
    namedValues = NamedValues(
        *(("rfUnknown", 0),
          ("rfDisabled", 1),
          ("rfInitialization", 2),
          ("rfNegotiation", 3),
          ("rfStandbyCold", 4),
          ("rfStandbyConfig", 5),
          ("rfStandbyFileSys", 6),
          ("rfStandbyBulk", 7),
          ("rfStandbyHot", 8),
          ("rfActiveFast", 9),
          ("rfActiveDrain", 10),
          ("rfActivePreconfig", 11),
          ("rfActivePostconfig", 12),
          ("rfActive", 13),
          ("rfActiveExtraload", 14))
    )


_CdbpRedundancyInfraState_Type.__name__ = "Integer32"
_CdbpRedundancyInfraState_Object = MibScalar
cdbpRedundancyInfraState = _CdbpRedundancyInfraState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 8),
    _CdbpRedundancyInfraState_Type()
)
cdbpRedundancyInfraState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRedundancyInfraState.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRedundancyInfraState.setDescription("This parameter indicates the current state of cisco redundancy infrastructure state. rfUnknown(0) - unknown state rfDisabled(1) - RF is not functioning at this time rfInitialization(2) - co-ordinating init with platform rfNegotiation(3) - initial negotiation with peer to determine active-standby rfStandbyCold(4) - peer is active, we're cold rfStandbyConfig(5) - sync config from active to standby rfStandbyFileSys(6) - sync file sys from active to standby rfStandbyBulk(7) - clients bulk sync from active to standby rfStandbyHot(8) - standby ready-n-able to be active rfActiveFast(9) - immediate notification of standby going active rfActiveDrain(10) - drain queued messages from peer rfActivePreconfig(11) - active and before config rfActivePostconfig(12) - active and post config rfActive(13) - actively processing new calls rfActiveExtraload(14) - actively processing new calls extra resources other Processing is failed and I have extra load.")
_CdbpRedundancyLastSwitchover_Type = SnmpAdminString
_CdbpRedundancyLastSwitchover_Object = MibScalar
cdbpRedundancyLastSwitchover = _CdbpRedundancyLastSwitchover_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 9),
    _CdbpRedundancyLastSwitchover_Type()
)
cdbpRedundancyLastSwitchover.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRedundancyLastSwitchover.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRedundancyLastSwitchover.setDescription("This object represents the Last Switchover Time.")
_CdbpLocalApplTable_Object = MibTable
cdbpLocalApplTable = _CdbpLocalApplTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 10)
)
if mibBuilder.loadTexts:
    cdbpLocalApplTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalApplTable.setDescription("The table listing the Diameter applications supported by this server.")
_CdbpLocalApplEntry_Object = MibTableRow
cdbpLocalApplEntry = _CdbpLocalApplEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 10, 1)
)
cdbpLocalApplEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalApplIndex"),
)
if mibBuilder.loadTexts:
    cdbpLocalApplEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalApplEntry.setDescription("A row entry representing a Diameter application on this server.")


class _CdbpLocalApplIndex_Type(Unsigned32):
    """Custom type cdbpLocalApplIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpLocalApplIndex_Type.__name__ = "Unsigned32"
_CdbpLocalApplIndex_Object = MibTableColumn
cdbpLocalApplIndex = _CdbpLocalApplIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 10, 1, 1),
    _CdbpLocalApplIndex_Type()
)
cdbpLocalApplIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpLocalApplIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalApplIndex.setDescription("A number uniquely identifying a supported Diameter application. Upon reload, cdbpLocalApplIndex values may be changed.")


class _CdbpLocalApplStorageType_Type(StorageType):
    """Custom type cdbpLocalApplStorageType based on StorageType"""
    defaultValue = 3


_CdbpLocalApplStorageType_Type.__name__ = "StorageType"
_CdbpLocalApplStorageType_Object = MibTableColumn
cdbpLocalApplStorageType = _CdbpLocalApplStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 10, 1, 2),
    _CdbpLocalApplStorageType_Type()
)
cdbpLocalApplStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpLocalApplStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalApplStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdbpLocalApplStorageType.setDescription("The storage type for this conceptual row. None of the columnar objects is writable when the conceptual row is permanent.")
_CdbpLocalApplRowStatus_Type = RowStatus
_CdbpLocalApplRowStatus_Object = MibTableColumn
cdbpLocalApplRowStatus = _CdbpLocalApplRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 10, 1, 3),
    _CdbpLocalApplRowStatus_Type()
)
cdbpLocalApplRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpLocalApplRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalApplRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdsgStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdbpLocalApplIndex has been set. cdbpLocalApplIndex may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdbpLocalApplStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdbpLocalApplStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdbpLocalApplStatus equal to values other than active(1) will be destroyed after timeout (5 minutes).")
_CdbpLocalVendorTable_Object = MibTable
cdbpLocalVendorTable = _CdbpLocalVendorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 11)
)
if mibBuilder.loadTexts:
    cdbpLocalVendorTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalVendorTable.setDescription("The table listing the vendor IDs supported by local Diameter.")
_CdbpLocalVendorEntry_Object = MibTableRow
cdbpLocalVendorEntry = _CdbpLocalVendorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 11, 1)
)
cdbpLocalVendorEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalVendorIndex"),
)
if mibBuilder.loadTexts:
    cdbpLocalVendorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalVendorEntry.setDescription("A row entry representing a vendor ID supported by local Diameter.")


class _CdbpLocalVendorIndex_Type(Unsigned32):
    """Custom type cdbpLocalVendorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpLocalVendorIndex_Type.__name__ = "Unsigned32"
_CdbpLocalVendorIndex_Object = MibTableColumn
cdbpLocalVendorIndex = _CdbpLocalVendorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 11, 1, 1),
    _CdbpLocalVendorIndex_Type()
)
cdbpLocalVendorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpLocalVendorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalVendorIndex.setDescription("A number uniquely identifying the vendor ID supported by local Diameter. Upon reload, cdbpLocalVendorIndex values may be changed.")


class _CdbpLocalVendorId_Type(Integer32):
    """Custom type cdbpLocalVendorId based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              9,
              10415,
              12645)
        )
    )
    namedValues = NamedValues(
        *(("diameterVendorIetf", 0),
          ("diameterVendorCisco", 9),
          ("diameterVendor3gpp", 10415),
          ("diameterVendorVodafone", 12645))
    )


_CdbpLocalVendorId_Type.__name__ = "Integer32"
_CdbpLocalVendorId_Object = MibTableColumn
cdbpLocalVendorId = _CdbpLocalVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 11, 1, 2),
    _CdbpLocalVendorId_Type()
)
cdbpLocalVendorId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpLocalVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalVendorId.setDescription("The active vendor ID used for peer connections. diameterVendorIetf(0) - Diameter vendor id ietf diameterVendorCisco(9) - Diameter vendor id cisco diameterVendor3gpp(10415) - Diameter vendor id 3gpp diameterVendorVodafone(12645) - Diameter vendor id vodafone.")


class _CdbpLocalVendorStorageType_Type(StorageType):
    """Custom type cdbpLocalVendorStorageType based on StorageType"""
    defaultValue = 3


_CdbpLocalVendorStorageType_Type.__name__ = "StorageType"
_CdbpLocalVendorStorageType_Object = MibTableColumn
cdbpLocalVendorStorageType = _CdbpLocalVendorStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 11, 1, 3),
    _CdbpLocalVendorStorageType_Type()
)
cdbpLocalVendorStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpLocalVendorStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalVendorStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdbpLocalVendorStorageType.setDescription("The storage type for this conceptual row. None of the objects are writable when the conceptual row is permanent.")
_CdbpLocalVendorRowStatus_Type = RowStatus
_CdbpLocalVendorRowStatus_Object = MibTableColumn
cdbpLocalVendorRowStatus = _CdbpLocalVendorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 11, 1, 4),
    _CdbpLocalVendorRowStatus_Type()
)
cdbpLocalVendorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpLocalVendorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalVendorRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdbpLocalVendorRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdbpLocalVendorId has been set. cdbpLocalVendorId may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdbpLocalVendorRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdbpLocalVendorRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdbpLocalVendorRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes).")
_CdbpAppAdvToPeerTable_Object = MibTable
cdbpAppAdvToPeerTable = _CdbpAppAdvToPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12)
)
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerTable.setDescription("The table listing the applications advertised by this host to each peer and the types of service supported: accounting, authentication or both.")
_CdbpAppAdvToPeerEntry_Object = MibTableRow
cdbpAppAdvToPeerEntry = _CdbpAppAdvToPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12, 1)
)
cdbpAppAdvToPeerEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIndex"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvToPeerVendorId"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvToPeerIndex"),
)
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerEntry.setDescription("A row entry representing a discovered or configured Diameter peer server.")


class _CdbpAppAdvToPeerVendorId_Type(Unsigned32):
    """Custom type cdbpAppAdvToPeerVendorId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpAppAdvToPeerVendorId_Type.__name__ = "Unsigned32"
_CdbpAppAdvToPeerVendorId_Object = MibTableColumn
cdbpAppAdvToPeerVendorId = _CdbpAppAdvToPeerVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12, 1, 1),
    _CdbpAppAdvToPeerVendorId_Type()
)
cdbpAppAdvToPeerVendorId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerVendorId.setDescription("The IANA Enterprise Code value assigned to the vendor of the Diameter device.")


class _CdbpAppAdvToPeerIndex_Type(Unsigned32):
    """Custom type cdbpAppAdvToPeerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpAppAdvToPeerIndex_Type.__name__ = "Unsigned32"
_CdbpAppAdvToPeerIndex_Object = MibTableColumn
cdbpAppAdvToPeerIndex = _CdbpAppAdvToPeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12, 1, 2),
    _CdbpAppAdvToPeerIndex_Type()
)
cdbpAppAdvToPeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerIndex.setDescription("A number uniquely identifying the Diameter applications advertised as supported by this host to each peer. Upon reload, cdbpAppAdvToPeerIndex values may be changed.")


class _CdbpAppAdvToPeerServices_Type(Integer32):
    """Custom type cdbpAppAdvToPeerServices based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("acct", 1),
          ("auth", 2),
          ("both", 3))
    )


_CdbpAppAdvToPeerServices_Type.__name__ = "Integer32"
_CdbpAppAdvToPeerServices_Object = MibTableColumn
cdbpAppAdvToPeerServices = _CdbpAppAdvToPeerServices_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12, 1, 3),
    _CdbpAppAdvToPeerServices_Type()
)
cdbpAppAdvToPeerServices.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerServices.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerServices.setDescription("The type of services supported for each application, accounting, authentication or both. acct(1) - accounting auth(2) - authentication both(3) - both accounting and authentication.")


class _CdbpAppAdvToPeerStorageType_Type(StorageType):
    """Custom type cdbpAppAdvToPeerStorageType based on StorageType"""
    defaultValue = 3


_CdbpAppAdvToPeerStorageType_Type.__name__ = "StorageType"
_CdbpAppAdvToPeerStorageType_Object = MibTableColumn
cdbpAppAdvToPeerStorageType = _CdbpAppAdvToPeerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12, 1, 4),
    _CdbpAppAdvToPeerStorageType_Type()
)
cdbpAppAdvToPeerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerStorageType.setDescription("The storage type for this conceptual row. None of the objects are writable when the conceptual row is permanent.")
_CdbpAppAdvToPeerRowStatus_Type = RowStatus
_CdbpAppAdvToPeerRowStatus_Object = MibTableColumn
cdbpAppAdvToPeerRowStatus = _CdbpAppAdvToPeerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 1, 12, 1, 5),
    _CdbpAppAdvToPeerRowStatus_Type()
)
cdbpAppAdvToPeerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvToPeerRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdbpAppAdvToPeerRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdbpAppAdvToPeerVendorId has been set. cdbpAppAdvToPeerVendorId may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdbpAppAdvToPeerRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdbpAppAdvToPeerRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdbpAppAdvToPeerRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes).")
_CdbpLocalStats_ObjectIdentity = ObjectIdentity
cdbpLocalStats = _CdbpLocalStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 2)
)
_CdbpLocalStatsTotalPacketsIn_Type = Counter32
_CdbpLocalStatsTotalPacketsIn_Object = MibScalar
cdbpLocalStatsTotalPacketsIn = _CdbpLocalStatsTotalPacketsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 2, 1),
    _CdbpLocalStatsTotalPacketsIn_Type()
)
cdbpLocalStatsTotalPacketsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalPacketsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalPacketsIn.setUnits("packets")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalPacketsIn.setDescription("The total number of packets received by Diameter Base Protocol.")
_CdbpLocalStatsTotalPacketsOut_Type = Counter32
_CdbpLocalStatsTotalPacketsOut_Object = MibScalar
cdbpLocalStatsTotalPacketsOut = _CdbpLocalStatsTotalPacketsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 2, 2),
    _CdbpLocalStatsTotalPacketsOut_Type()
)
cdbpLocalStatsTotalPacketsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalPacketsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalPacketsOut.setUnits("packets")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalPacketsOut.setDescription("The total number of packets transmitted by Diameter Base Protocol.")
_CdbpLocalStatsTotalUpTime_Type = TimeTicks
_CdbpLocalStatsTotalUpTime_Object = MibScalar
cdbpLocalStatsTotalUpTime = _CdbpLocalStatsTotalUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 2, 3),
    _CdbpLocalStatsTotalUpTime_Type()
)
cdbpLocalStatsTotalUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalStatsTotalUpTime.setDescription("This object represents the total time the Diameter server has been up until now.")
_CdbpLocalResetTime_Type = TimeTicks
_CdbpLocalResetTime_Object = MibScalar
cdbpLocalResetTime = _CdbpLocalResetTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 2, 4),
    _CdbpLocalResetTime_Type()
)
cdbpLocalResetTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpLocalResetTime.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalResetTime.setDescription("If the server keeps persistent state (e.g., a process) and supports a 'reset' operation (e.g., can be told to re-read configuration files), this value will be the time elapsed (in hundredths of a second) since the server was 'reset'. For software that does not have persistence or does not support a 'reset' operation, this value will be zero.")


class _CdbpLocalConfigReset_Type(Integer32):
    """Custom type cdbpLocalConfigReset based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("reset", 2),
          ("initializing", 3),
          ("running", 4))
    )


_CdbpLocalConfigReset_Type.__name__ = "Integer32"
_CdbpLocalConfigReset_Object = MibScalar
cdbpLocalConfigReset = _CdbpLocalConfigReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 2, 5),
    _CdbpLocalConfigReset_Type()
)
cdbpLocalConfigReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdbpLocalConfigReset.setStatus("current")
if mibBuilder.loadTexts:
    cdbpLocalConfigReset.setDescription("Status/action object to reinitialize any persistent server state. When set to reset(2), any persistent server state (such as a process) is reinitialized as if the server had just been started. This value will never be returned by a read operation. When read, one of the following values will be returned: other(1) - server in some unknown state. reset(2) - command to reinitialize server state. initializing(3) - server (re)initializing. running(4) - server currently running.")
_CdbpPeerCfgs_ObjectIdentity = ObjectIdentity
cdbpPeerCfgs = _CdbpPeerCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3)
)
_CdbpPeerTable_Object = MibTable
cdbpPeerTable = _CdbpPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cdbpPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerTable.setDescription("The table listing information regarding the discovered or configured Diameter peer servers.")
_CdbpPeerEntry_Object = MibTableRow
cdbpPeerEntry = _CdbpPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1)
)
cdbpPeerEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIndex"),
)
if mibBuilder.loadTexts:
    cdbpPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerEntry.setDescription("A row entry representing a discovered or configured Diameter peer server.")


class _CdbpPeerIndex_Type(Unsigned32):
    """Custom type cdbpPeerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpPeerIndex_Type.__name__ = "Unsigned32"
_CdbpPeerIndex_Object = MibTableColumn
cdbpPeerIndex = _CdbpPeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 1),
    _CdbpPeerIndex_Type()
)
cdbpPeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpPeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerIndex.setDescription("A number uniquely identifying each Diameter peer with which the host server communicates. Upon reload, cdbpPeerIndex values may be changed.")
_CdbpPeerId_Type = SnmpAdminString
_CdbpPeerId_Object = MibTableColumn
cdbpPeerId = _CdbpPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 2),
    _CdbpPeerId_Type()
)
cdbpPeerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerId.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerId.setDescription("The server identifier for the Diameter peer. It must be unique and non-empty.")


class _CdbpPeerPortConnect_Type(Unsigned32):
    """Custom type cdbpPeerPortConnect based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CdbpPeerPortConnect_Type.__name__ = "Unsigned32"
_CdbpPeerPortConnect_Object = MibTableColumn
cdbpPeerPortConnect = _CdbpPeerPortConnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 3),
    _CdbpPeerPortConnect_Type()
)
cdbpPeerPortConnect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerPortConnect.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerPortConnect.setDescription("The connection port this server used to connect to the Diameter peer. If there is no active connection, this value will be zero(0).")


class _CdbpPeerPortListen_Type(Unsigned32):
    """Custom type cdbpPeerPortListen based on Unsigned32"""
    defaultValue = 3868

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CdbpPeerPortListen_Type.__name__ = "Unsigned32"
_CdbpPeerPortListen_Object = MibTableColumn
cdbpPeerPortListen = _CdbpPeerPortListen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 4),
    _CdbpPeerPortListen_Type()
)
cdbpPeerPortListen.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerPortListen.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerPortListen.setDescription("The port the server is listening on.")


class _CdbpPeerProtocol_Type(Integer32):
    """Custom type cdbpPeerProtocol based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("tcp", 1),
          ("sctp", 2))
    )


_CdbpPeerProtocol_Type.__name__ = "Integer32"
_CdbpPeerProtocol_Object = MibTableColumn
cdbpPeerProtocol = _CdbpPeerProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 5),
    _CdbpPeerProtocol_Type()
)
cdbpPeerProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerProtocol.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerProtocol.setDescription("The transport protocol (tcp/sctp) the Diameter peer is using. tcp(1) - Transmission Control Protocol sctp(2) - Stream Control Transmission Protocol.")


class _CdbpPeerSecurity_Type(Integer32):
    """Custom type cdbpPeerSecurity based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("tls", 2),
          ("ipsec", 3))
    )


_CdbpPeerSecurity_Type.__name__ = "Integer32"
_CdbpPeerSecurity_Object = MibTableColumn
cdbpPeerSecurity = _CdbpPeerSecurity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 6),
    _CdbpPeerSecurity_Type()
)
cdbpPeerSecurity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerSecurity.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerSecurity.setDescription("The security the Diameter peer is using. other(1) - Unknown Security Protocol. tls(2) - Transport Layer Security Protocol. ipsec(3) - Internet Protocol Security.")


class _CdbpPeerFirmwareRevision_Type(Unsigned32):
    """Custom type cdbpPeerFirmwareRevision based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpPeerFirmwareRevision_Type.__name__ = "Unsigned32"
_CdbpPeerFirmwareRevision_Object = MibTableColumn
cdbpPeerFirmwareRevision = _CdbpPeerFirmwareRevision_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 7),
    _CdbpPeerFirmwareRevision_Type()
)
cdbpPeerFirmwareRevision.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerFirmwareRevision.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerFirmwareRevision.setDescription("Firmware revision of peer. If no firmware revision, the revision of the Diameter software module may be reported instead.")


class _CdbpPeerStorageType_Type(StorageType):
    """Custom type cdbpPeerStorageType based on StorageType"""
    defaultValue = 3


_CdbpPeerStorageType_Type.__name__ = "StorageType"
_CdbpPeerStorageType_Object = MibTableColumn
cdbpPeerStorageType = _CdbpPeerStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 8),
    _CdbpPeerStorageType_Type()
)
cdbpPeerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdbpPeerStorageType.setDescription("The storage type for this conceptual row. Only cdbpPeerPortListen object is writable when the conceptual row is permanent.")
_CdbpPeerRowStatus_Type = RowStatus
_CdbpPeerRowStatus_Object = MibTableColumn
cdbpPeerRowStatus = _CdbpPeerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 1, 1, 9),
    _CdbpPeerRowStatus_Type()
)
cdbpPeerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdbpPeerRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdbpPeerId has been set. cdbpPeerId may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdbpPeerRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdbpPeerRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdbpPeerRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes).")
_CdbpPeerIpAddrTable_Object = MibTable
cdbpPeerIpAddrTable = _CdbpPeerIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cdbpPeerIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerIpAddrTable.setDescription("The table listing the Diameter server IP Addresses.")
_CdbpPeerIpAddrEntry_Object = MibTableRow
cdbpPeerIpAddrEntry = _CdbpPeerIpAddrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 2, 1)
)
cdbpPeerIpAddrEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIndex"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIpAddressIndex"),
)
if mibBuilder.loadTexts:
    cdbpPeerIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerIpAddrEntry.setDescription("A row entry representing peer Diameter server IP Addresses.")


class _CdbpPeerIpAddressIndex_Type(Unsigned32):
    """Custom type cdbpPeerIpAddressIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpPeerIpAddressIndex_Type.__name__ = "Unsigned32"
_CdbpPeerIpAddressIndex_Object = MibTableColumn
cdbpPeerIpAddressIndex = _CdbpPeerIpAddressIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 2, 1, 1),
    _CdbpPeerIpAddressIndex_Type()
)
cdbpPeerIpAddressIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpPeerIpAddressIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerIpAddressIndex.setDescription("A number uniquely identifying the number of IP Addresses supported by all Diameter peers.")
_CdbpPeerIpAddressType_Type = InetAddressType
_CdbpPeerIpAddressType_Object = MibTableColumn
cdbpPeerIpAddressType = _CdbpPeerIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 2, 1, 2),
    _CdbpPeerIpAddressType_Type()
)
cdbpPeerIpAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerIpAddressType.setDescription("The type of address stored in diameterPeerIpAddress.")
_CdbpPeerIpAddress_Type = IpAddress
_CdbpPeerIpAddress_Object = MibTableColumn
cdbpPeerIpAddress = _CdbpPeerIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 2, 1, 3),
    _CdbpPeerIpAddress_Type()
)
cdbpPeerIpAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cdbpPeerIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerIpAddress.setDescription("The active IP Address(es) used for connections.")
_CdbpAppAdvFromPeerTable_Object = MibTable
cdbpAppAdvFromPeerTable = _CdbpAppAdvFromPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 3)
)
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerTable.setDescription("The table listing the applications advertised by each peer to this host and the types of service supported: accounting, authentication or both.")
_CdbpAppAdvFromPeerEntry_Object = MibTableRow
cdbpAppAdvFromPeerEntry = _CdbpAppAdvFromPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 3, 1)
)
cdbpAppAdvFromPeerEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIndex"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvFromPeerVendorId"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvFromPeerIndex"),
)
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerEntry.setDescription("A row entry representing a discovered or configured Diameter peer server.")


class _CdbpAppAdvFromPeerVendorId_Type(Unsigned32):
    """Custom type cdbpAppAdvFromPeerVendorId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpAppAdvFromPeerVendorId_Type.__name__ = "Unsigned32"
_CdbpAppAdvFromPeerVendorId_Object = MibTableColumn
cdbpAppAdvFromPeerVendorId = _CdbpAppAdvFromPeerVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 3, 1, 1),
    _CdbpAppAdvFromPeerVendorId_Type()
)
cdbpAppAdvFromPeerVendorId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerVendorId.setDescription("The IANA Enterprise Code value assigned to the vendor of the Diameter device.")


class _CdbpAppAdvFromPeerIndex_Type(Unsigned32):
    """Custom type cdbpAppAdvFromPeerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpAppAdvFromPeerIndex_Type.__name__ = "Unsigned32"
_CdbpAppAdvFromPeerIndex_Object = MibTableColumn
cdbpAppAdvFromPeerIndex = _CdbpAppAdvFromPeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 3, 1, 2),
    _CdbpAppAdvFromPeerIndex_Type()
)
cdbpAppAdvFromPeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerIndex.setDescription("A number uniquely identifying the applications advertised as supported from each Diameter peer.")


class _CdbpAppAdvFromPeerType_Type(Integer32):
    """Custom type cdbpAppAdvFromPeerType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("acct", 1),
          ("auth", 2),
          ("both", 3))
    )


_CdbpAppAdvFromPeerType_Type.__name__ = "Integer32"
_CdbpAppAdvFromPeerType_Object = MibTableColumn
cdbpAppAdvFromPeerType = _CdbpAppAdvFromPeerType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 3, 1, 3),
    _CdbpAppAdvFromPeerType_Type()
)
cdbpAppAdvFromPeerType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpAppAdvFromPeerType.setDescription("The type of services supported for each application, accounting, authentication or both. acct(1) - accounting auth(2) - authentication both(3) - both accounting and authentication.")
_CdbpPeerVendorTable_Object = MibTable
cdbpPeerVendorTable = _CdbpPeerVendorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 4)
)
if mibBuilder.loadTexts:
    cdbpPeerVendorTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerVendorTable.setDescription("The table listing the Vendor IDs supported by the peer.")
_CdbpPeerVendorEntry_Object = MibTableRow
cdbpPeerVendorEntry = _CdbpPeerVendorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 4, 1)
)
cdbpPeerVendorEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIndex"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerVendorIndex"),
)
if mibBuilder.loadTexts:
    cdbpPeerVendorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerVendorEntry.setDescription("A row entry representing a Vendor ID supported by the peer.")


class _CdbpPeerVendorIndex_Type(Unsigned32):
    """Custom type cdbpPeerVendorIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpPeerVendorIndex_Type.__name__ = "Unsigned32"
_CdbpPeerVendorIndex_Object = MibTableColumn
cdbpPeerVendorIndex = _CdbpPeerVendorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 4, 1, 1),
    _CdbpPeerVendorIndex_Type()
)
cdbpPeerVendorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpPeerVendorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerVendorIndex.setDescription("A number uniquely identifying the Vendor ID supported by the peer. Upon reload, cdbpPeerVendorIndex values may be changed.")


class _CdbpPeerVendorId_Type(Integer32):
    """Custom type cdbpPeerVendorId based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              9,
              10415,
              12645)
        )
    )
    namedValues = NamedValues(
        *(("diameterVendorIetf", 0),
          ("diameterVendorCisco", 9),
          ("diameterVendor3gpp", 10415),
          ("diameterVendorVodafone", 12645))
    )


_CdbpPeerVendorId_Type.__name__ = "Integer32"
_CdbpPeerVendorId_Object = MibTableColumn
cdbpPeerVendorId = _CdbpPeerVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 4, 1, 2),
    _CdbpPeerVendorId_Type()
)
cdbpPeerVendorId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerVendorId.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerVendorId.setDescription("The active vendor ID used for peer connections. diameterVendorIetf(0) - Diameter vendor id ietf diameterVendorCisco(9) - Diameter vendor id cisco diameterVendor3gpp(10415) - Diameter vendor id 3gpp diameterVendorVodafone(12645) - Diameter vendor id vodafone.")


class _CdbpPeerVendorStorageType_Type(StorageType):
    """Custom type cdbpPeerVendorStorageType based on StorageType"""
    defaultValue = 3


_CdbpPeerVendorStorageType_Type.__name__ = "StorageType"
_CdbpPeerVendorStorageType_Object = MibTableColumn
cdbpPeerVendorStorageType = _CdbpPeerVendorStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 4, 1, 3),
    _CdbpPeerVendorStorageType_Type()
)
cdbpPeerVendorStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerVendorStorageType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerVendorStorageType.setReference("Textual Conventions for SMIv2, Section 2.")
if mibBuilder.loadTexts:
    cdbpPeerVendorStorageType.setDescription("The storage type for this conceptual row. None of the objects are writable when the conceptual row is permanent.")
_CdbpPeerVendorRowStatus_Type = RowStatus
_CdbpPeerVendorRowStatus_Object = MibTableColumn
cdbpPeerVendorRowStatus = _CdbpPeerVendorRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 3, 4, 1, 4),
    _CdbpPeerVendorRowStatus_Type()
)
cdbpPeerVendorRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cdbpPeerVendorRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerVendorRowStatus.setDescription("The status of this conceptual row. To create a row in this table, a manager must set this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the cdbpPeerVendorRowStatus column is 'notReady'. In particular, a newly created row cannot be made active until the corresponding cdbpPeerVendorId has been set. Also, a newly created row cannot be made active until the corresponding 'cdbpPeerIndex' has been set. cdbpPeerVendorId may not be modified while the value of this object is active(1): An attempt to set these objects while the value of cdbpPeerVendorRowStatus is active(1) will result in an inconsistentValue error. Entries in this table with cdbpPeerVendorRowStatus equal to active(1) remain in the table until destroyed. Entries in this table with cdbpPeerVendorRowStatus equal to values other than active(1) will be destroyed after timeout (5 minutes).")
_CdbpPeerStats_ObjectIdentity = ObjectIdentity
cdbpPeerStats = _CdbpPeerStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4)
)
_CdbpPeerStatsTable_Object = MibTable
cdbpPeerStatsTable = _CdbpPeerStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cdbpPeerStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsTable.setDescription("The table listing the Diameter peer statistics.")
_CdbpPeerStatsEntry_Object = MibTableRow
cdbpPeerStatsEntry = _CdbpPeerStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1)
)
cdbpPeerStatsEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIndex"),
)
if mibBuilder.loadTexts:
    cdbpPeerStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsEntry.setDescription("A row entry representing a Diameter peer.")


class _CdbpPeerStatsState_Type(Integer32):
    """Custom type cdbpPeerStatsState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("closed", 1),
          ("waitConnAck", 2),
          ("waitICEA", 3),
          ("elect", 4),
          ("waitReturns", 5),
          ("rOpen", 6),
          ("iOpen", 7),
          ("closing", 8))
    )


_CdbpPeerStatsState_Type.__name__ = "Integer32"
_CdbpPeerStatsState_Object = MibTableColumn
cdbpPeerStatsState = _CdbpPeerStatsState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 1),
    _CdbpPeerStatsState_Type()
)
cdbpPeerStatsState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsState.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsState.setDescription("Connection state in the Peer State Machine of the peer with which this Diameter server is communicating. closed(1) - Connection closed with this peer. waitConnAck(2) - Waiting for an acknowledgment from this peer. waitICEA(3) - Waiting for a Capabilities-Exchange- Answer from this peer. elect(4) - When the peer and the server are both trying to bring up a connection with each other at the same time. An election process begins which determines which socket remains open. waitReturns(5) - Waiting for election returns. r-open(6) - Responder transport connection is used for communication. i-open(7) - Initiator transport connection is used for communication. closing(8) - Actively closing and doing cleanup.")
_CdbpPeerStatsStateDuration_Type = TimeTicks
_CdbpPeerStatsStateDuration_Object = MibTableColumn
cdbpPeerStatsStateDuration = _CdbpPeerStatsStateDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 2),
    _CdbpPeerStatsStateDuration_Type()
)
cdbpPeerStatsStateDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsStateDuration.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsStateDuration.setDescription("This object represents the Peer state duration.")


class _CdbpPeerStatsLastDiscCause_Type(Integer32):
    """Custom type cdbpPeerStatsLastDiscCause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("rebooting", 1),
          ("busy", 2),
          ("doNotWantToTalk", 3),
          ("election", 4))
    )


_CdbpPeerStatsLastDiscCause_Type.__name__ = "Integer32"
_CdbpPeerStatsLastDiscCause_Object = MibTableColumn
cdbpPeerStatsLastDiscCause = _CdbpPeerStatsLastDiscCause_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 3),
    _CdbpPeerStatsLastDiscCause_Type()
)
cdbpPeerStatsLastDiscCause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsLastDiscCause.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsLastDiscCause.setDescription("The last cause for a peers disconnection. rebooting(1) - A scheduled reboot is imminent. busy(2) - The peer's internal resources are constrained, and it has determined that the transport connection needs to be shutdown. doNotWantToTalk(3) - The peer has determined that it does not see a need for the transport connection to exist, since it does not expect any messages to be exchanged in the foreseeable future. electionLost(4) - The peer has determined that it has lost the election process and has therefore disconnected the transport connection.")


class _CdbpPeerStatsWhoInitDisconnect_Type(Integer32):
    """Custom type cdbpPeerStatsWhoInitDisconnect based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("host", 1),
          ("peer", 2))
    )


_CdbpPeerStatsWhoInitDisconnect_Type.__name__ = "Integer32"
_CdbpPeerStatsWhoInitDisconnect_Object = MibTableColumn
cdbpPeerStatsWhoInitDisconnect = _CdbpPeerStatsWhoInitDisconnect_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 4),
    _CdbpPeerStatsWhoInitDisconnect_Type()
)
cdbpPeerStatsWhoInitDisconnect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsWhoInitDisconnect.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsWhoInitDisconnect.setDescription("Did the host or peer initiate the disconnect? host(1) - If this server initiated the disconnect. peer(2) - If the peer with which this server was connected initiated the disconnect.")


class _CdbpPeerStatsDWCurrentStatus_Type(Integer32):
    """Custom type cdbpPeerStatsDWCurrentStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("okay", 1),
          ("suspect", 2),
          ("down", 3),
          ("reopen", 4))
    )


_CdbpPeerStatsDWCurrentStatus_Type.__name__ = "Integer32"
_CdbpPeerStatsDWCurrentStatus_Object = MibTableColumn
cdbpPeerStatsDWCurrentStatus = _CdbpPeerStatsDWCurrentStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 5),
    _CdbpPeerStatsDWCurrentStatus_Type()
)
cdbpPeerStatsDWCurrentStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWCurrentStatus.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWCurrentStatus.setDescription("This object indicates the connection status. okay(1) - Indicates the connection is presumed working. suspect(2) - Indicates the connection is possibly congested or down. down(3) - The peer is no longer reachable, causing the transport connection to be shutdown. reopen(4) - Three watchdog messages are exchanged with accepted round trip times, and the connection to the peer is considered stabilized.")
_CdbpPeerStatsTimeoutConnAtmpts_Type = Counter32
_CdbpPeerStatsTimeoutConnAtmpts_Object = MibTableColumn
cdbpPeerStatsTimeoutConnAtmpts = _CdbpPeerStatsTimeoutConnAtmpts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 6),
    _CdbpPeerStatsTimeoutConnAtmpts_Type()
)
cdbpPeerStatsTimeoutConnAtmpts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsTimeoutConnAtmpts.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsTimeoutConnAtmpts.setUnits("attempts")
if mibBuilder.loadTexts:
    cdbpPeerStatsTimeoutConnAtmpts.setDescription("If there is no transport connection with a peer, this is the number of times the server attempts to connect to that peer. This is reset on disconnection.")
_CdbpPeerStatsASRsIn_Type = Counter32
_CdbpPeerStatsASRsIn_Object = MibTableColumn
cdbpPeerStatsASRsIn = _CdbpPeerStatsASRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 7),
    _CdbpPeerStatsASRsIn_Type()
)
cdbpPeerStatsASRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsASRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsASRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsASRsIn.setDescription("Abort-Session-Request messages received from the peer.")
_CdbpPeerStatsASRsOut_Type = Counter32
_CdbpPeerStatsASRsOut_Object = MibTableColumn
cdbpPeerStatsASRsOut = _CdbpPeerStatsASRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 8),
    _CdbpPeerStatsASRsOut_Type()
)
cdbpPeerStatsASRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsASRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsASRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsASRsOut.setDescription("Abort-Session-Request messages sent to the peer.")
_CdbpPeerStatsASAsIn_Type = Counter32
_CdbpPeerStatsASAsIn_Object = MibTableColumn
cdbpPeerStatsASAsIn = _CdbpPeerStatsASAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 9),
    _CdbpPeerStatsASAsIn_Type()
)
cdbpPeerStatsASAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsASAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsASAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsASAsIn.setDescription("Number of Abort-Session-Answer messages received from the peer.")
_CdbpPeerStatsASAsOut_Type = Counter32
_CdbpPeerStatsASAsOut_Object = MibTableColumn
cdbpPeerStatsASAsOut = _CdbpPeerStatsASAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 10),
    _CdbpPeerStatsASAsOut_Type()
)
cdbpPeerStatsASAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsASAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsASAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsASAsOut.setDescription("Number of Abort-Session-Answer messages sent to the peer.")
_CdbpPeerStatsACRsIn_Type = Counter32
_CdbpPeerStatsACRsIn_Object = MibTableColumn
cdbpPeerStatsACRsIn = _CdbpPeerStatsACRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 11),
    _CdbpPeerStatsACRsIn_Type()
)
cdbpPeerStatsACRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsACRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsACRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsACRsIn.setDescription("Number of Accounting-Request messages received from the peer.")
_CdbpPeerStatsACRsOut_Type = Counter32
_CdbpPeerStatsACRsOut_Object = MibTableColumn
cdbpPeerStatsACRsOut = _CdbpPeerStatsACRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 12),
    _CdbpPeerStatsACRsOut_Type()
)
cdbpPeerStatsACRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsACRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsACRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsACRsOut.setDescription("Number of Accounting-Request messages sent to the peer.")
_CdbpPeerStatsACAsIn_Type = Counter32
_CdbpPeerStatsACAsIn_Object = MibTableColumn
cdbpPeerStatsACAsIn = _CdbpPeerStatsACAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 13),
    _CdbpPeerStatsACAsIn_Type()
)
cdbpPeerStatsACAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsACAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsACAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsACAsIn.setDescription("Number of Accounting-Answer messages received from the peer.")
_CdbpPeerStatsACAsOut_Type = Counter32
_CdbpPeerStatsACAsOut_Object = MibTableColumn
cdbpPeerStatsACAsOut = _CdbpPeerStatsACAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 14),
    _CdbpPeerStatsACAsOut_Type()
)
cdbpPeerStatsACAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsACAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsACAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsACAsOut.setDescription("Number of Accounting-Answer messages sent to the peer.")
_CdbpPeerStatsCERsIn_Type = Counter32
_CdbpPeerStatsCERsIn_Object = MibTableColumn
cdbpPeerStatsCERsIn = _CdbpPeerStatsCERsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 15),
    _CdbpPeerStatsCERsIn_Type()
)
cdbpPeerStatsCERsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsCERsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsCERsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsCERsIn.setDescription("Number of Capabilities-Exchange-Request messages received from the peer.")
_CdbpPeerStatsCERsOut_Type = Counter32
_CdbpPeerStatsCERsOut_Object = MibTableColumn
cdbpPeerStatsCERsOut = _CdbpPeerStatsCERsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 16),
    _CdbpPeerStatsCERsOut_Type()
)
cdbpPeerStatsCERsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsCERsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsCERsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsCERsOut.setDescription("Number of Capabilities-Exchange-Request messages sent to the peer.")
_CdbpPeerStatsCEAsIn_Type = Counter32
_CdbpPeerStatsCEAsIn_Object = MibTableColumn
cdbpPeerStatsCEAsIn = _CdbpPeerStatsCEAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 17),
    _CdbpPeerStatsCEAsIn_Type()
)
cdbpPeerStatsCEAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsCEAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsCEAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsCEAsIn.setDescription("Number of Capabilities-Exchange-Answer messages received from the peer.")
_CdbpPeerStatsCEAsOut_Type = Counter32
_CdbpPeerStatsCEAsOut_Object = MibTableColumn
cdbpPeerStatsCEAsOut = _CdbpPeerStatsCEAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 18),
    _CdbpPeerStatsCEAsOut_Type()
)
cdbpPeerStatsCEAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsCEAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsCEAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsCEAsOut.setDescription("Number of Capabilities-Exchange-Answer messages sent to the peer.")
_CdbpPeerStatsDWRsIn_Type = Counter32
_CdbpPeerStatsDWRsIn_Object = MibTableColumn
cdbpPeerStatsDWRsIn = _CdbpPeerStatsDWRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 19),
    _CdbpPeerStatsDWRsIn_Type()
)
cdbpPeerStatsDWRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWRsIn.setDescription("Number of Device-Watchdog-Request messages received from the peer.")
_CdbpPeerStatsDWRsOut_Type = Counter32
_CdbpPeerStatsDWRsOut_Object = MibTableColumn
cdbpPeerStatsDWRsOut = _CdbpPeerStatsDWRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 20),
    _CdbpPeerStatsDWRsOut_Type()
)
cdbpPeerStatsDWRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWRsOut.setDescription("Number of Device-Watchdog-Request messages sent to the peer.")
_CdbpPeerStatsDWAsIn_Type = Counter32
_CdbpPeerStatsDWAsIn_Object = MibTableColumn
cdbpPeerStatsDWAsIn = _CdbpPeerStatsDWAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 21),
    _CdbpPeerStatsDWAsIn_Type()
)
cdbpPeerStatsDWAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWAsIn.setDescription("Number of Device-Watchdog-Answer messages received from the peer.")
_CdbpPeerStatsDWAsOut_Type = Counter32
_CdbpPeerStatsDWAsOut_Object = MibTableColumn
cdbpPeerStatsDWAsOut = _CdbpPeerStatsDWAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 22),
    _CdbpPeerStatsDWAsOut_Type()
)
cdbpPeerStatsDWAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWAsOut.setDescription("Number of Device-Watchdog-Answer messages sent to the peer.")
_CdbpPeerStatsDPRsIn_Type = Counter32
_CdbpPeerStatsDPRsIn_Object = MibTableColumn
cdbpPeerStatsDPRsIn = _CdbpPeerStatsDPRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 23),
    _CdbpPeerStatsDPRsIn_Type()
)
cdbpPeerStatsDPRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPRsIn.setDescription("Number of Disconnect-Peer-Request messages received.")
_CdbpPeerStatsDPRsOut_Type = Counter32
_CdbpPeerStatsDPRsOut_Object = MibTableColumn
cdbpPeerStatsDPRsOut = _CdbpPeerStatsDPRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 24),
    _CdbpPeerStatsDPRsOut_Type()
)
cdbpPeerStatsDPRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPRsOut.setDescription("Number of Disconnect-Peer-Request messages sent.")
_CdbpPeerStatsDPAsIn_Type = Counter32
_CdbpPeerStatsDPAsIn_Object = MibTableColumn
cdbpPeerStatsDPAsIn = _CdbpPeerStatsDPAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 25),
    _CdbpPeerStatsDPAsIn_Type()
)
cdbpPeerStatsDPAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPAsIn.setDescription("Number of Disconnect-Peer-Answer messages received.")
_CdbpPeerStatsDPAsOut_Type = Counter32
_CdbpPeerStatsDPAsOut_Object = MibTableColumn
cdbpPeerStatsDPAsOut = _CdbpPeerStatsDPAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 26),
    _CdbpPeerStatsDPAsOut_Type()
)
cdbpPeerStatsDPAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsDPAsOut.setDescription("Number of Disconnect-Peer-Answer messages sent.")
_CdbpPeerStatsRARsIn_Type = Counter32
_CdbpPeerStatsRARsIn_Object = MibTableColumn
cdbpPeerStatsRARsIn = _CdbpPeerStatsRARsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 27),
    _CdbpPeerStatsRARsIn_Type()
)
cdbpPeerStatsRARsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsRARsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsRARsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsRARsIn.setDescription("Number of Re-Auth-Request messages received.")
_CdbpPeerStatsRARsOut_Type = Counter32
_CdbpPeerStatsRARsOut_Object = MibTableColumn
cdbpPeerStatsRARsOut = _CdbpPeerStatsRARsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 28),
    _CdbpPeerStatsRARsOut_Type()
)
cdbpPeerStatsRARsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsRARsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsRARsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsRARsOut.setDescription("Number of Re-Auth-Request messages sent.")
_CdbpPeerStatsRAAsIn_Type = Counter32
_CdbpPeerStatsRAAsIn_Object = MibTableColumn
cdbpPeerStatsRAAsIn = _CdbpPeerStatsRAAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 29),
    _CdbpPeerStatsRAAsIn_Type()
)
cdbpPeerStatsRAAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsRAAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsRAAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsRAAsIn.setDescription("Number of Re-Auth-Answer messages received.")
_CdbpPeerStatsRAAsOut_Type = Counter32
_CdbpPeerStatsRAAsOut_Object = MibTableColumn
cdbpPeerStatsRAAsOut = _CdbpPeerStatsRAAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 30),
    _CdbpPeerStatsRAAsOut_Type()
)
cdbpPeerStatsRAAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsRAAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsRAAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsRAAsOut.setDescription("Number of Re-Auth-Answer messages sent.")
_CdbpPeerStatsSTRsIn_Type = Counter32
_CdbpPeerStatsSTRsIn_Object = MibTableColumn
cdbpPeerStatsSTRsIn = _CdbpPeerStatsSTRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 31),
    _CdbpPeerStatsSTRsIn_Type()
)
cdbpPeerStatsSTRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTRsIn.setDescription("Number of Session-Termination-Request messages received from the peer.")
_CdbpPeerStatsSTRsOut_Type = Counter32
_CdbpPeerStatsSTRsOut_Object = MibTableColumn
cdbpPeerStatsSTRsOut = _CdbpPeerStatsSTRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 32),
    _CdbpPeerStatsSTRsOut_Type()
)
cdbpPeerStatsSTRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTRsOut.setDescription("Number of Session-Termination-Request messages sent to the peer.")
_CdbpPeerStatsSTAsIn_Type = Counter32
_CdbpPeerStatsSTAsIn_Object = MibTableColumn
cdbpPeerStatsSTAsIn = _CdbpPeerStatsSTAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 33),
    _CdbpPeerStatsSTAsIn_Type()
)
cdbpPeerStatsSTAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTAsIn.setDescription("Number of Session-Termination-Answer messages received from the peer.")
_CdbpPeerStatsSTAsOut_Type = Counter32
_CdbpPeerStatsSTAsOut_Object = MibTableColumn
cdbpPeerStatsSTAsOut = _CdbpPeerStatsSTAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 34),
    _CdbpPeerStatsSTAsOut_Type()
)
cdbpPeerStatsSTAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpPeerStatsSTAsOut.setDescription("Number of Session-Termination-Answer messages sent to the peer.")
_CdbpPeerStatsDWReqTimer_Type = TimeTicks
_CdbpPeerStatsDWReqTimer_Object = MibTableColumn
cdbpPeerStatsDWReqTimer = _CdbpPeerStatsDWReqTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 35),
    _CdbpPeerStatsDWReqTimer_Type()
)
cdbpPeerStatsDWReqTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWReqTimer.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsDWReqTimer.setDescription("Device-Watchdog Request Timer, which is the interval between packets sent to peers.")
_CdbpPeerStatsRedirectEvents_Type = Counter32
_CdbpPeerStatsRedirectEvents_Object = MibTableColumn
cdbpPeerStatsRedirectEvents = _CdbpPeerStatsRedirectEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 36),
    _CdbpPeerStatsRedirectEvents_Type()
)
cdbpPeerStatsRedirectEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsRedirectEvents.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsRedirectEvents.setDescription("Redirect Event count, which is the number of redirects sent from a peer.")
_CdbpPeerStatsAccDupRequests_Type = Counter32
_CdbpPeerStatsAccDupRequests_Object = MibTableColumn
cdbpPeerStatsAccDupRequests = _CdbpPeerStatsAccDupRequests_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 37),
    _CdbpPeerStatsAccDupRequests_Type()
)
cdbpPeerStatsAccDupRequests.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccDupRequests.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccDupRequests.setDescription("The number of duplicate Diameter Accounting-Request packets received.")
_CdbpPeerStatsMalformedReqsts_Type = Counter32
_CdbpPeerStatsMalformedReqsts_Object = MibTableColumn
cdbpPeerStatsMalformedReqsts = _CdbpPeerStatsMalformedReqsts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 38),
    _CdbpPeerStatsMalformedReqsts_Type()
)
cdbpPeerStatsMalformedReqsts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsMalformedReqsts.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsMalformedReqsts.setDescription("The number of malformed Diameter packets received.")
_CdbpPeerStatsAccsNotRecorded_Type = Counter32
_CdbpPeerStatsAccsNotRecorded_Object = MibTableColumn
cdbpPeerStatsAccsNotRecorded = _CdbpPeerStatsAccsNotRecorded_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 39),
    _CdbpPeerStatsAccsNotRecorded_Type()
)
cdbpPeerStatsAccsNotRecorded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccsNotRecorded.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccsNotRecorded.setDescription("The number of Diameter Accounting-Request packets which were received and responded to but not recorded.")
_CdbpPeerStatsAccRetrans_Type = Counter32
_CdbpPeerStatsAccRetrans_Object = MibTableColumn
cdbpPeerStatsAccRetrans = _CdbpPeerStatsAccRetrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 40),
    _CdbpPeerStatsAccRetrans_Type()
)
cdbpPeerStatsAccRetrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccRetrans.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccRetrans.setDescription("The number of Diameter Accounting-Request packets retransmitted to this Diameter server.")
_CdbpPeerStatsTotalRetrans_Type = Counter32
_CdbpPeerStatsTotalRetrans_Object = MibTableColumn
cdbpPeerStatsTotalRetrans = _CdbpPeerStatsTotalRetrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 41),
    _CdbpPeerStatsTotalRetrans_Type()
)
cdbpPeerStatsTotalRetrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsTotalRetrans.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsTotalRetrans.setDescription("The number of Diameter packets retransmitted to this Diameter server, not to include Diameter Accounting-Request packets retransmitted.")
_CdbpPeerStatsAccPendReqstsOut_Type = Gauge32
_CdbpPeerStatsAccPendReqstsOut_Object = MibTableColumn
cdbpPeerStatsAccPendReqstsOut = _CdbpPeerStatsAccPendReqstsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 42),
    _CdbpPeerStatsAccPendReqstsOut_Type()
)
cdbpPeerStatsAccPendReqstsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccPendReqstsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccPendReqstsOut.setDescription("The number of Diameter Accounting-Request packets sent to this peer that have not yet timed out or received a response. This variable is incremented when an Accounting-Request is sent to this server and decremented due to receipt of an Accounting-Response, a timeout or a retransmission.")
_CdbpPeerStatsAccReqstsDropped_Type = Counter32
_CdbpPeerStatsAccReqstsDropped_Object = MibTableColumn
cdbpPeerStatsAccReqstsDropped = _CdbpPeerStatsAccReqstsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 43),
    _CdbpPeerStatsAccReqstsDropped_Type()
)
cdbpPeerStatsAccReqstsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccReqstsDropped.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsAccReqstsDropped.setDescription("The number of Accounting-Requests to this server that have been dropped.")
_CdbpPeerStatsHByHDropMessages_Type = Counter32
_CdbpPeerStatsHByHDropMessages_Object = MibTableColumn
cdbpPeerStatsHByHDropMessages = _CdbpPeerStatsHByHDropMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 44),
    _CdbpPeerStatsHByHDropMessages_Type()
)
cdbpPeerStatsHByHDropMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsHByHDropMessages.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsHByHDropMessages.setDescription("An answer message that is received with an unknown hop-by-hop identifier. Does not include accounting requests dropped.")
_CdbpPeerStatsEToEDupMessages_Type = Counter32
_CdbpPeerStatsEToEDupMessages_Object = MibTableColumn
cdbpPeerStatsEToEDupMessages = _CdbpPeerStatsEToEDupMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 45),
    _CdbpPeerStatsEToEDupMessages_Type()
)
cdbpPeerStatsEToEDupMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsEToEDupMessages.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsEToEDupMessages.setDescription("Duplicate answer messages that are to be locally consumed. Does not include duplicate accounting requests received.")
_CdbpPeerStatsUnknownTypes_Type = Counter32
_CdbpPeerStatsUnknownTypes_Object = MibTableColumn
cdbpPeerStatsUnknownTypes = _CdbpPeerStatsUnknownTypes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 46),
    _CdbpPeerStatsUnknownTypes_Type()
)
cdbpPeerStatsUnknownTypes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsUnknownTypes.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsUnknownTypes.setDescription("The number of Diameter packets of unknown type which were received.")
_CdbpPeerStatsProtocolErrors_Type = Counter32
_CdbpPeerStatsProtocolErrors_Object = MibTableColumn
cdbpPeerStatsProtocolErrors = _CdbpPeerStatsProtocolErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 47),
    _CdbpPeerStatsProtocolErrors_Type()
)
cdbpPeerStatsProtocolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsProtocolErrors.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsProtocolErrors.setDescription("This object represents the Number of protocol errors returned to peer, but not including redirects.")
_CdbpPeerStatsTransientFailures_Type = Counter32
_CdbpPeerStatsTransientFailures_Object = MibTableColumn
cdbpPeerStatsTransientFailures = _CdbpPeerStatsTransientFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 48),
    _CdbpPeerStatsTransientFailures_Type()
)
cdbpPeerStatsTransientFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsTransientFailures.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsTransientFailures.setDescription("This object represents the transient failure count.")
_CdbpPeerStatsPermanentFailures_Type = Counter32
_CdbpPeerStatsPermanentFailures_Object = MibTableColumn
cdbpPeerStatsPermanentFailures = _CdbpPeerStatsPermanentFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 49),
    _CdbpPeerStatsPermanentFailures_Type()
)
cdbpPeerStatsPermanentFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsPermanentFailures.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsPermanentFailures.setDescription("This object represents the Number of permanent failures returned to peer.")
_CdbpPeerStatsTransportDown_Type = Counter32
_CdbpPeerStatsTransportDown_Object = MibTableColumn
cdbpPeerStatsTransportDown = _CdbpPeerStatsTransportDown_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 4, 1, 1, 50),
    _CdbpPeerStatsTransportDown_Type()
)
cdbpPeerStatsTransportDown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpPeerStatsTransportDown.setStatus("current")
if mibBuilder.loadTexts:
    cdbpPeerStatsTransportDown.setDescription("This object represents the Number of unexpected transport failures.")
_CdbpRealmCfgs_ObjectIdentity = ObjectIdentity
cdbpRealmCfgs = _CdbpRealmCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 5)
)
_CdbpRealmKnownPeersTable_Object = MibTable
cdbpRealmKnownPeersTable = _CdbpRealmKnownPeersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersTable.setDescription("The table listing the Diameter realms and known peers.")
_CdbpRealmKnownPeersEntry_Object = MibTableRow
cdbpRealmKnownPeersEntry = _CdbpRealmKnownPeersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 5, 1, 1)
)
cdbpRealmKnownPeersEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteIndex"),
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmKnownPeersIndex"),
)
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersEntry.setDescription("A row entry representing a Diameter realm and known peers.")


class _CdbpRealmKnownPeersIndex_Type(Unsigned32):
    """Custom type cdbpRealmKnownPeersIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpRealmKnownPeersIndex_Type.__name__ = "Unsigned32"
_CdbpRealmKnownPeersIndex_Object = MibTableColumn
cdbpRealmKnownPeersIndex = _CdbpRealmKnownPeersIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 5, 1, 1, 1),
    _CdbpRealmKnownPeersIndex_Type()
)
cdbpRealmKnownPeersIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersIndex.setDescription("A number uniquely identifying a peer known to this realm. Upon reload, cdbpRealmKnownPeersIndex values may be changed.")


class _CdbpRealmKnownPeers_Type(Unsigned32):
    """Custom type cdbpRealmKnownPeers based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpRealmKnownPeers_Type.__name__ = "Unsigned32"
_CdbpRealmKnownPeers_Object = MibTableColumn
cdbpRealmKnownPeers = _CdbpRealmKnownPeers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 5, 1, 1, 2),
    _CdbpRealmKnownPeers_Type()
)
cdbpRealmKnownPeers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeers.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeers.setDescription("The index of the peer this realm knows about. This is an ordered list, where the ordering signifies the order in which the peers are tried. Same as the cdbpPeerIndex")


class _CdbpRealmKnownPeersChosen_Type(Integer32):
    """Custom type cdbpRealmKnownPeersChosen based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("roundRobin", 1),
          ("loadBalance", 2),
          ("firstPreferred", 3),
          ("mostRecentFirst", 4),
          ("other", 5))
    )


_CdbpRealmKnownPeersChosen_Type.__name__ = "Integer32"
_CdbpRealmKnownPeersChosen_Object = MibTableColumn
cdbpRealmKnownPeersChosen = _CdbpRealmKnownPeersChosen_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 5, 1, 1, 3),
    _CdbpRealmKnownPeersChosen_Type()
)
cdbpRealmKnownPeersChosen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersChosen.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmKnownPeersChosen.setDescription("How the realm chooses which peer to send packets to. roundRobin(1) - The peer used for each transaction is selected based on the order in which peers are configured. loadBalance(2) - The peer used for each transaction is based on the load metric (maybe implementation dependent) of all peers defined for the realm, with the least loaded server selected first. firstPreferred(3) - The first defined server is always used for transactions unless failover occurs. mostRecentFirst(4) - The most recently used server is used first for each transaction.")
_CdbpRealmStats_ObjectIdentity = ObjectIdentity
cdbpRealmStats = _CdbpRealmStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6)
)
_CdbpRealmMessageRouteTable_Object = MibTable
cdbpRealmMessageRouteTable = _CdbpRealmMessageRouteTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteTable.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteTable.setDescription("The table listing the Diameter realm-based message route information.")
_CdbpRealmMessageRouteEntry_Object = MibTableRow
cdbpRealmMessageRouteEntry = _CdbpRealmMessageRouteEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1)
)
cdbpRealmMessageRouteEntry.setIndexNames(
    (0, "CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteIndex"),
)
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteEntry.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteEntry.setDescription("A row entry representing a Diameter realm based message route server.")


class _CdbpRealmMessageRouteIndex_Type(Unsigned32):
    """Custom type cdbpRealmMessageRouteIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpRealmMessageRouteIndex_Type.__name__ = "Unsigned32"
_CdbpRealmMessageRouteIndex_Object = MibTableColumn
cdbpRealmMessageRouteIndex = _CdbpRealmMessageRouteIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 1),
    _CdbpRealmMessageRouteIndex_Type()
)
cdbpRealmMessageRouteIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteIndex.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteIndex.setDescription("A number uniquely identifying each realm.")
_CdbpRealmMessageRouteRealm_Type = SnmpAdminString
_CdbpRealmMessageRouteRealm_Object = MibTableColumn
cdbpRealmMessageRouteRealm = _CdbpRealmMessageRouteRealm_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 2),
    _CdbpRealmMessageRouteRealm_Type()
)
cdbpRealmMessageRouteRealm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRealm.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRealm.setDescription("This object represents the realm name")


class _CdbpRealmMessageRouteApp_Type(Unsigned32):
    """Custom type cdbpRealmMessageRouteApp based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CdbpRealmMessageRouteApp_Type.__name__ = "Unsigned32"
_CdbpRealmMessageRouteApp_Object = MibTableColumn
cdbpRealmMessageRouteApp = _CdbpRealmMessageRouteApp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 3),
    _CdbpRealmMessageRouteApp_Type()
)
cdbpRealmMessageRouteApp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteApp.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteApp.setDescription("Application id used to route packets to this realm.")


class _CdbpRealmMessageRouteType_Type(Integer32):
    """Custom type cdbpRealmMessageRouteType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("acct", 1),
          ("auth", 2),
          ("both", 3))
    )


_CdbpRealmMessageRouteType_Type.__name__ = "Integer32"
_CdbpRealmMessageRouteType_Object = MibTableColumn
cdbpRealmMessageRouteType = _CdbpRealmMessageRouteType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 4),
    _CdbpRealmMessageRouteType_Type()
)
cdbpRealmMessageRouteType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteType.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteType.setDescription("The types of service supported for each realm application: accounting, authentication or both. acct(1) - accounting auth(2) - authentication both(3) - both accounting and authentication.")


class _CdbpRealmMessageRouteAction_Type(Integer32):
    """Custom type cdbpRealmMessageRouteAction based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("local", 1),
          ("relay", 2),
          ("proxy", 3),
          ("redirect", 4))
    )


_CdbpRealmMessageRouteAction_Type.__name__ = "Integer32"
_CdbpRealmMessageRouteAction_Object = MibTableColumn
cdbpRealmMessageRouteAction = _CdbpRealmMessageRouteAction_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 5),
    _CdbpRealmMessageRouteAction_Type()
)
cdbpRealmMessageRouteAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteAction.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteAction.setDescription("The action is used to identify how a message should be treated based on the realm, application and type. local(1) - Diameter messages that resolve to a route entry with the Local Action set to Local can be satisfied locally, and do not need to be routed to another server. relay(2) - All Diameter messages that fall within this category MUST be routed to a next-hop server, without modifying any non-routing AVPs. proxy(3) - All Diameter messages that fall within this category MUST be routed to a next-hop server. redirect(4) - Diameter messages that fall within this category MUST have the identity of the home Diameter server(s) appended, and returned to the sender of the message.")
_CdbpRealmMessageRouteACRsIn_Type = Counter32
_CdbpRealmMessageRouteACRsIn_Object = MibTableColumn
cdbpRealmMessageRouteACRsIn = _CdbpRealmMessageRouteACRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 6),
    _CdbpRealmMessageRouteACRsIn_Type()
)
cdbpRealmMessageRouteACRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACRsIn.setDescription("Number of Accounting-Request messages received from the realm.")
_CdbpRealmMessageRouteACRsOut_Type = Counter32
_CdbpRealmMessageRouteACRsOut_Object = MibTableColumn
cdbpRealmMessageRouteACRsOut = _CdbpRealmMessageRouteACRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 7),
    _CdbpRealmMessageRouteACRsOut_Type()
)
cdbpRealmMessageRouteACRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACRsOut.setDescription("Number of Accounting-Request messages sent to the realm.")
_CdbpRealmMessageRouteACAsIn_Type = Counter32
_CdbpRealmMessageRouteACAsIn_Object = MibTableColumn
cdbpRealmMessageRouteACAsIn = _CdbpRealmMessageRouteACAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 8),
    _CdbpRealmMessageRouteACAsIn_Type()
)
cdbpRealmMessageRouteACAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACAsIn.setDescription("Number of Accounting-Answer messages received from the realm.")
_CdbpRealmMessageRouteACAsOut_Type = Counter32
_CdbpRealmMessageRouteACAsOut_Object = MibTableColumn
cdbpRealmMessageRouteACAsOut = _CdbpRealmMessageRouteACAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 9),
    _CdbpRealmMessageRouteACAsOut_Type()
)
cdbpRealmMessageRouteACAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteACAsOut.setDescription("Number of Accounting-Answer messages sent to the realm.")
_CdbpRealmMessageRouteRARsIn_Type = Counter32
_CdbpRealmMessageRouteRARsIn_Object = MibTableColumn
cdbpRealmMessageRouteRARsIn = _CdbpRealmMessageRouteRARsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 10),
    _CdbpRealmMessageRouteRARsIn_Type()
)
cdbpRealmMessageRouteRARsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRARsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRARsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRARsIn.setDescription("Number of Re-Auth-Request messages received from the realm.")
_CdbpRealmMessageRouteRARsOut_Type = Counter32
_CdbpRealmMessageRouteRARsOut_Object = MibTableColumn
cdbpRealmMessageRouteRARsOut = _CdbpRealmMessageRouteRARsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 11),
    _CdbpRealmMessageRouteRARsOut_Type()
)
cdbpRealmMessageRouteRARsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRARsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRARsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRARsOut.setDescription("Number of Re-Auth-Request messages sent to the realm.")
_CdbpRealmMessageRouteRAAsIn_Type = Counter32
_CdbpRealmMessageRouteRAAsIn_Object = MibTableColumn
cdbpRealmMessageRouteRAAsIn = _CdbpRealmMessageRouteRAAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 12),
    _CdbpRealmMessageRouteRAAsIn_Type()
)
cdbpRealmMessageRouteRAAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRAAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRAAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRAAsIn.setDescription("Number of Re-Auth-Answer messages received from the realm.")
_CdbpRealmMessageRouteRAAsOut_Type = Counter32
_CdbpRealmMessageRouteRAAsOut_Object = MibTableColumn
cdbpRealmMessageRouteRAAsOut = _CdbpRealmMessageRouteRAAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 13),
    _CdbpRealmMessageRouteRAAsOut_Type()
)
cdbpRealmMessageRouteRAAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRAAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRAAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteRAAsOut.setDescription("Number of Re-Auth-Answer messages sent to the realm.")
_CdbpRealmMessageRouteSTRsIn_Type = Counter32
_CdbpRealmMessageRouteSTRsIn_Object = MibTableColumn
cdbpRealmMessageRouteSTRsIn = _CdbpRealmMessageRouteSTRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 14),
    _CdbpRealmMessageRouteSTRsIn_Type()
)
cdbpRealmMessageRouteSTRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTRsIn.setDescription("Number of Session-Termination-Request messages received from the realm.")
_CdbpRealmMessageRouteSTRsOut_Type = Counter32
_CdbpRealmMessageRouteSTRsOut_Object = MibTableColumn
cdbpRealmMessageRouteSTRsOut = _CdbpRealmMessageRouteSTRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 15),
    _CdbpRealmMessageRouteSTRsOut_Type()
)
cdbpRealmMessageRouteSTRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTRsOut.setDescription("Number of Session-Termination-Request messages sent to the realm.")
_CdbpRealmMessageRouteSTAsIn_Type = Counter32
_CdbpRealmMessageRouteSTAsIn_Object = MibTableColumn
cdbpRealmMessageRouteSTAsIn = _CdbpRealmMessageRouteSTAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 16),
    _CdbpRealmMessageRouteSTAsIn_Type()
)
cdbpRealmMessageRouteSTAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTAsIn.setDescription("Number of Session-Termination-Answer messages received from the realm.")
_CdbpRealmMessageRouteSTAsOut_Type = Counter32
_CdbpRealmMessageRouteSTAsOut_Object = MibTableColumn
cdbpRealmMessageRouteSTAsOut = _CdbpRealmMessageRouteSTAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 17),
    _CdbpRealmMessageRouteSTAsOut_Type()
)
cdbpRealmMessageRouteSTAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteSTAsOut.setDescription("Number of Session-Termination-Answer messages sent to the realm.")
_CdbpRealmMessageRouteASRsIn_Type = Counter32
_CdbpRealmMessageRouteASRsIn_Object = MibTableColumn
cdbpRealmMessageRouteASRsIn = _CdbpRealmMessageRouteASRsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 18),
    _CdbpRealmMessageRouteASRsIn_Type()
)
cdbpRealmMessageRouteASRsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASRsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASRsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASRsIn.setDescription("Number of Abort-Session-Request messages received from the realm.")
_CdbpRealmMessageRouteASRsOut_Type = Counter32
_CdbpRealmMessageRouteASRsOut_Object = MibTableColumn
cdbpRealmMessageRouteASRsOut = _CdbpRealmMessageRouteASRsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 19),
    _CdbpRealmMessageRouteASRsOut_Type()
)
cdbpRealmMessageRouteASRsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASRsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASRsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASRsOut.setDescription("Number of Abort-Session-Request messages sent to the realm.")
_CdbpRealmMessageRouteASAsIn_Type = Counter32
_CdbpRealmMessageRouteASAsIn_Object = MibTableColumn
cdbpRealmMessageRouteASAsIn = _CdbpRealmMessageRouteASAsIn_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 20),
    _CdbpRealmMessageRouteASAsIn_Type()
)
cdbpRealmMessageRouteASAsIn.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASAsIn.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASAsIn.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASAsIn.setDescription("Number of Abort-Session-Answer messages received from the realm.")
_CdbpRealmMessageRouteASAsOut_Type = Counter32
_CdbpRealmMessageRouteASAsOut_Object = MibTableColumn
cdbpRealmMessageRouteASAsOut = _CdbpRealmMessageRouteASAsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 21),
    _CdbpRealmMessageRouteASAsOut_Type()
)
cdbpRealmMessageRouteASAsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASAsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASAsOut.setUnits("messages")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteASAsOut.setDescription("Number of Abort-Session-Answer messages sent to the realm.")
_CdbpRealmMessageRouteAccRetrans_Type = Counter32
_CdbpRealmMessageRouteAccRetrans_Object = MibTableColumn
cdbpRealmMessageRouteAccRetrans = _CdbpRealmMessageRouteAccRetrans_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 22),
    _CdbpRealmMessageRouteAccRetrans_Type()
)
cdbpRealmMessageRouteAccRetrans.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteAccRetrans.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteAccRetrans.setDescription("The number of Diameter accounting packets retransmitted to this realm.")
_CdbpRealmMessageRouteAccDupReqsts_Type = Counter32
_CdbpRealmMessageRouteAccDupReqsts_Object = MibTableColumn
cdbpRealmMessageRouteAccDupReqsts = _CdbpRealmMessageRouteAccDupReqsts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 23),
    _CdbpRealmMessageRouteAccDupReqsts_Type()
)
cdbpRealmMessageRouteAccDupReqsts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteAccDupReqsts.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteAccDupReqsts.setDescription("The number of duplicate Diameter accounting packets sent to this realm.")
_CdbpRealmMessageRoutePendReqstsOut_Type = Gauge32
_CdbpRealmMessageRoutePendReqstsOut_Object = MibTableColumn
cdbpRealmMessageRoutePendReqstsOut = _CdbpRealmMessageRoutePendReqstsOut_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 24),
    _CdbpRealmMessageRoutePendReqstsOut_Type()
)
cdbpRealmMessageRoutePendReqstsOut.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRoutePendReqstsOut.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRoutePendReqstsOut.setDescription("The number of Diameter Accounting-Request packets sent to this peer that have not yet timed out or received a response. This variable is incremented when an Accounting-Request is sent to this server and decremented due to receipt of an Accounting-Response, a timeout or a retransmission.")
_CdbpRealmMessageRouteReqstsDrop_Type = Counter32
_CdbpRealmMessageRouteReqstsDrop_Object = MibTableColumn
cdbpRealmMessageRouteReqstsDrop = _CdbpRealmMessageRouteReqstsDrop_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 6, 1, 1, 25),
    _CdbpRealmMessageRouteReqstsDrop_Type()
)
cdbpRealmMessageRouteReqstsDrop.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteReqstsDrop.setStatus("current")
if mibBuilder.loadTexts:
    cdbpRealmMessageRouteReqstsDrop.setDescription("The number of requests dropped by this realm.")
_CdbpTrapCfgs_ObjectIdentity = ObjectIdentity
cdbpTrapCfgs = _CdbpTrapCfgs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 7)
)


class _CiscoDiaBaseProtEnableProtocolErrorNotif_Type(TruthValue):
    """Custom type ciscoDiaBaseProtEnableProtocolErrorNotif based on TruthValue"""
    defaultValue = 2


_CiscoDiaBaseProtEnableProtocolErrorNotif_Type.__name__ = "TruthValue"
_CiscoDiaBaseProtEnableProtocolErrorNotif_Object = MibScalar
ciscoDiaBaseProtEnableProtocolErrorNotif = _CiscoDiaBaseProtEnableProtocolErrorNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 7, 1),
    _CiscoDiaBaseProtEnableProtocolErrorNotif_Type()
)
ciscoDiaBaseProtEnableProtocolErrorNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnableProtocolErrorNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnableProtocolErrorNotif.setDescription("Setting the value of this object to true(1) enables the ciscoDiaBaseProtProtocolErrorNotif notification.")


class _CiscoDiaBaseProtEnableTransientFailureNotif_Type(TruthValue):
    """Custom type ciscoDiaBaseProtEnableTransientFailureNotif based on TruthValue"""
    defaultValue = 2


_CiscoDiaBaseProtEnableTransientFailureNotif_Type.__name__ = "TruthValue"
_CiscoDiaBaseProtEnableTransientFailureNotif_Object = MibScalar
ciscoDiaBaseProtEnableTransientFailureNotif = _CiscoDiaBaseProtEnableTransientFailureNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 7, 2),
    _CiscoDiaBaseProtEnableTransientFailureNotif_Type()
)
ciscoDiaBaseProtEnableTransientFailureNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnableTransientFailureNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnableTransientFailureNotif.setDescription("Setting the value of this object to true(1) enables the ciscoDiaBaseProtTransientFailureNotif notification.")


class _CiscoDiaBaseProtEnablePermanentFailureNotif_Type(TruthValue):
    """Custom type ciscoDiaBaseProtEnablePermanentFailureNotif based on TruthValue"""
    defaultValue = 2


_CiscoDiaBaseProtEnablePermanentFailureNotif_Type.__name__ = "TruthValue"
_CiscoDiaBaseProtEnablePermanentFailureNotif_Object = MibScalar
ciscoDiaBaseProtEnablePermanentFailureNotif = _CiscoDiaBaseProtEnablePermanentFailureNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 7, 3),
    _CiscoDiaBaseProtEnablePermanentFailureNotif_Type()
)
ciscoDiaBaseProtEnablePermanentFailureNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnablePermanentFailureNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnablePermanentFailureNotif.setDescription("Setting the value of this object to true(1) enables the ciscoDiaBaseProtPermanentFailureNotif notification.")


class _CiscoDiaBaseProtEnablePeerConnectionDownNotif_Type(TruthValue):
    """Custom type ciscoDiaBaseProtEnablePeerConnectionDownNotif based on TruthValue"""
    defaultValue = 2


_CiscoDiaBaseProtEnablePeerConnectionDownNotif_Type.__name__ = "TruthValue"
_CiscoDiaBaseProtEnablePeerConnectionDownNotif_Object = MibScalar
ciscoDiaBaseProtEnablePeerConnectionDownNotif = _CiscoDiaBaseProtEnablePeerConnectionDownNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 7, 4),
    _CiscoDiaBaseProtEnablePeerConnectionDownNotif_Type()
)
ciscoDiaBaseProtEnablePeerConnectionDownNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnablePeerConnectionDownNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnablePeerConnectionDownNotif.setDescription("Setting the value of this object to true(1) enables the ciscoDiaBaseProtPeerConnectionDownNotif notification.")


class _CiscoDiaBaseProtEnablePeerConnectionUpNotif_Type(TruthValue):
    """Custom type ciscoDiaBaseProtEnablePeerConnectionUpNotif based on TruthValue"""
    defaultValue = 2


_CiscoDiaBaseProtEnablePeerConnectionUpNotif_Type.__name__ = "TruthValue"
_CiscoDiaBaseProtEnablePeerConnectionUpNotif_Object = MibScalar
ciscoDiaBaseProtEnablePeerConnectionUpNotif = _CiscoDiaBaseProtEnablePeerConnectionUpNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 1, 7, 5),
    _CiscoDiaBaseProtEnablePeerConnectionUpNotif_Type()
)
ciscoDiaBaseProtEnablePeerConnectionUpNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnablePeerConnectionUpNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiaBaseProtEnablePeerConnectionUpNotif.setDescription("Setting the value of this object to true(1) enables the ciscoDiaBaseProtPeerConnectionUpNotif notification.")
_CiscoDiameterBasePMIBConform_ObjectIdentity = ObjectIdentity
ciscoDiameterBasePMIBConform = _CiscoDiameterBasePMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2)
)
_CiscoDiameterBasePMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoDiameterBasePMIBCompliances = _CiscoDiameterBasePMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 1)
)
_CiscoDiameterBasePMIBGroups_ObjectIdentity = ObjectIdentity
ciscoDiameterBasePMIBGroups = _CiscoDiameterBasePMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2)
)

# Managed Objects groups

ciscoDiameterBasePMIBLocalCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 1)
)
ciscoDiameterBasePMIBLocalCfgGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalRealm"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRedundancyEnabled"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRedundancyInfraState"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRedundancyLastSwitchover"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalOriginHost"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalVendorId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalVendorStorageType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalVendorRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBLocalCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBLocalCfgGroup.setDescription("A collection of objects providing configuration common to the server.")

ciscoDiameterBasePMIBPeerCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 2)
)
ciscoDiameterBasePMIBPeerCfgGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerPortConnect"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerPortListen"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerProtocol"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerSecurity"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerFirmwareRevision"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStorageType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerRowStatus"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIpAddressType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerIpAddress"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerVendorId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerVendorStorageType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerVendorRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerCfgGroup.setDescription("A collection of objects providing configuration of the Diameter peers.")

ciscoDiameterBasePMIBPeerStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 3)
)
ciscoDiameterBasePMIBPeerStatsGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsState"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsStateDuration"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsLastDiscCause"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsWhoInitDisconnect"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWCurrentStatus"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsTimeoutConnAtmpts"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsASRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsASRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsASAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsASAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsACRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsACRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsACAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsACAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsCERsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsCERsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsCEAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsCEAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDPRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDPRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDPAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDPAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsRARsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsRARsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsRAAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsRAAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsSTRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsSTRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsSTAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsSTAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWReqTimer"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsRedirectEvents"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsAccDupRequests"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsMalformedReqsts"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsAccsNotRecorded"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsAccRetrans"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsTotalRetrans"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsAccPendReqstsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsAccReqstsDropped"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsHByHDropMessages"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsEToEDupMessages"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsUnknownTypes"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsProtocolErrors"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsTransientFailures"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsPermanentFailures"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsTransportDown"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerStatsGroup.setDescription("A collection of objects providing statistics of the Diameter peers.")

ciscoDiameterBasePMIBTrapCfgGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 5)
)
ciscoDiameterBasePMIBTrapCfgGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtEnableProtocolErrorNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtEnableTransientFailureNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtEnablePermanentFailureNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtEnablePeerConnectionDownNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtEnablePeerConnectionUpNotif"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBTrapCfgGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBTrapCfgGroup.setDescription("A collection of objects providing configuration for base protocol notifications.")

ciscoDiameterBasePMIBLocalCfgSkippedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 6)
)
ciscoDiameterBasePMIBLocalCfgSkippedGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalIpAddrType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalIpAddress"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalTcpListenPort"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalSctpListenPort"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalStatsTotalPacketsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalStatsTotalPacketsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalStatsTotalUpTime"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalResetTime"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalConfigReset"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalApplStorageType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalApplRowStatus"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvToPeerServices"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvToPeerStorageType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvToPeerRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBLocalCfgSkippedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBLocalCfgSkippedGroup.setDescription("A collection of objects providing configuration common to the server.")

ciscoDiameterBasePMIBLocalStatsSkippedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 7)
)
ciscoDiameterBasePMIBLocalStatsSkippedGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalStatsTotalPacketsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalStatsTotalPacketsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalStatsTotalUpTime"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalResetTime"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalConfigReset"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBLocalStatsSkippedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBLocalStatsSkippedGroup.setDescription("A collection of objects providing statistics common to the server.")

ciscoDiameterBasePMIBPeerCfgSkippedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 8)
)
ciscoDiameterBasePMIBPeerCfgSkippedGroup.setObjects(
    ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpAppAdvFromPeerType")
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerCfgSkippedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerCfgSkippedGroup.setDescription("A collection of objects providing configuration for Diameter peers.")

ciscoDiameterBasePMIBPeerStatsSkippedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 9)
)
ciscoDiameterBasePMIBPeerStatsSkippedGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWCurrentStatus"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsDWReqTimer"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsRedirectEvents"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsAccDupRequests"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsEToEDupMessages"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerStatsSkippedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBPeerStatsSkippedGroup.setDescription("A collection of objects providing statistics of Diameter peers.")

ciscoDiameterBasePMIBRealmCfgSkippedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 10)
)
ciscoDiameterBasePMIBRealmCfgSkippedGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmKnownPeers"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmKnownPeersChosen"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBRealmCfgSkippedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBRealmCfgSkippedGroup.setDescription("A collection of objects providing configuration for realm message routing.")

ciscoDiameterBasePMIBRealmStatsSkippedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 11)
)
ciscoDiameterBasePMIBRealmStatsSkippedGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteRealm"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteApp"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteType"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteAction"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteACRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteACRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteACAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteACAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteRARsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteRARsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteRAAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteRAAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteSTRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteSTRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteSTAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteSTAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteASRsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteASRsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteASAsIn"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteASAsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteAccRetrans"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteAccDupReqsts"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRoutePendReqstsOut"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpRealmMessageRouteReqstsDrop"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBRealmStatsSkippedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBRealmStatsSkippedGroup.setDescription("A collection of objects providing statistics of realm message routing.")


# Notification objects

ciscoDiaBaseProtProtocolErrorNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 0, 1)
)
ciscoDiaBaseProtProtocolErrorNotif.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsProtocolErrors"))
)
if mibBuilder.loadTexts:
    ciscoDiaBaseProtProtocolErrorNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiaBaseProtProtocolErrorNotif.setDescription("An ciscoDiaBaseProtProtocolErrorNotif notification is sent when both the following conditions are true: 1) the value of ciscoDiaBaseProtEnableProtocolErrorNotif is true(1) 2) the value of cdbpPeerStatsProtocolErrors changes. It can be utilized by an NMS to trigger logical/physical entity table maintenance polls.")

ciscoDiaBaseProtTransientFailureNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 0, 2)
)
ciscoDiaBaseProtTransientFailureNotif.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsTransientFailures"))
)
if mibBuilder.loadTexts:
    ciscoDiaBaseProtTransientFailureNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiaBaseProtTransientFailureNotif.setDescription("An ciscoDiaBaseProtTransientFailureNotif notification is sent when both the following conditions are true: 1) the value of ciscoDiaBaseProtEnableTransientFailureNotif is true(1) 2) the value of cdbpPeerStatsTransientFailures changes. It can be utilized by an NMS to trigger logical/physical entity table maintenance polls.")

ciscoDiaBaseProtPermanentFailureNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 0, 3)
)
ciscoDiaBaseProtPermanentFailureNotif.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerStatsPermanentFailures"))
)
if mibBuilder.loadTexts:
    ciscoDiaBaseProtPermanentFailureNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiaBaseProtPermanentFailureNotif.setDescription("An ciscoDiaBaseProtPermanentFailureNotif notification is sent when both the following conditions are true: 1) the value of ciscoDiaBaseProtEnablePermanentFailureNotif is true(1) 2) the value of cdbpPeerStatsPermanentFailures changes. It can be utilized by an NMS to trigger logical/physical entity table maintenance polls.")

ciscoDiaBaseProtPeerConnectionDownNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 0, 4)
)
ciscoDiaBaseProtPeerConnectionDownNotif.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerId"))
)
if mibBuilder.loadTexts:
    ciscoDiaBaseProtPeerConnectionDownNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiaBaseProtPeerConnectionDownNotif.setDescription("An ciscoDiaBaseProtPeerConnectionDownNotif notification is sent when both the following conditions are true: 1) the value of ciscoDiaBaseProtEnablePeerConnectionDownNotif is true(1) 2) cdbpPeerStatsState changes to closed(1). It can be utilized by an NMS to trigger logical/physical entity table maintenance polls.")

ciscoDiaBaseProtPeerConnectionUpNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 0, 5)
)
ciscoDiaBaseProtPeerConnectionUpNotif.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpLocalId"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "cdbpPeerId"))
)
if mibBuilder.loadTexts:
    ciscoDiaBaseProtPeerConnectionUpNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiaBaseProtPeerConnectionUpNotif.setDescription("An ciscoDiaBaseProtPeerConnectionUpNotif notification is sent when both the following conditions are true: 1) the value of ciscoDiaBaseProtEnablePeerConnectionUpNotif is true(1) 2) the value of cdbpPeerStatsState changes to either rOpen(6)or iOpen(7). It can be utilized by an NMS to trigger logical/physical entity table maintenance polls.")


# Notifications groups

ciscoDiameterBasePMIBNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 2, 4)
)
ciscoDiameterBasePMIBNotificationsGroup.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtProtocolErrorNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtTransientFailureNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtPermanentFailureNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtPeerConnectionDownNotif"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiaBaseProtPeerConnectionUpNotif"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBNotificationsGroup.setDescription("The set of notifications which an agent is required to implement.")


# Agent capabilities


# Module compliance

ciscoDiameterBasePMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 133, 2, 1, 1)
)
ciscoDiameterBasePMIBCompliance.setObjects(
      *(("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBLocalCfgGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBPeerCfgGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBPeerStatsGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBNotificationsGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBTrapCfgGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBLocalCfgSkippedGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBLocalStatsSkippedGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBPeerCfgSkippedGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBPeerStatsSkippedGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBRealmCfgSkippedGroup"),
        ("CISCO-DIAMETER-BASE-PROTOCOL-MIB", "ciscoDiameterBasePMIBRealmStatsSkippedGroup"))
)
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoDiameterBasePMIBCompliance.setDescription("The compliance statement for Diameter Base Protocol entities.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DIAMETER-BASE-PROTOCOL-MIB",
    **{"ciscoDiameterBasePMIB": ciscoDiameterBasePMIB,
       "ciscoDiameterBasePMIBNotifs": ciscoDiameterBasePMIBNotifs,
       "ciscoDiaBaseProtProtocolErrorNotif": ciscoDiaBaseProtProtocolErrorNotif,
       "ciscoDiaBaseProtTransientFailureNotif": ciscoDiaBaseProtTransientFailureNotif,
       "ciscoDiaBaseProtPermanentFailureNotif": ciscoDiaBaseProtPermanentFailureNotif,
       "ciscoDiaBaseProtPeerConnectionDownNotif": ciscoDiaBaseProtPeerConnectionDownNotif,
       "ciscoDiaBaseProtPeerConnectionUpNotif": ciscoDiaBaseProtPeerConnectionUpNotif,
       "ciscoDiameterBasePMIBObjects": ciscoDiameterBasePMIBObjects,
       "cdbpLocalCfgs": cdbpLocalCfgs,
       "cdbpLocalId": cdbpLocalId,
       "cdbpLocalIpAddrTable": cdbpLocalIpAddrTable,
       "cdbpLocalIpAddrEntry": cdbpLocalIpAddrEntry,
       "cdbpLocalIpAddrIndex": cdbpLocalIpAddrIndex,
       "cdbpLocalIpAddrType": cdbpLocalIpAddrType,
       "cdbpLocalIpAddress": cdbpLocalIpAddress,
       "cdbpLocalTcpListenPort": cdbpLocalTcpListenPort,
       "cdbpLocalSctpListenPort": cdbpLocalSctpListenPort,
       "cdbpLocalOriginHost": cdbpLocalOriginHost,
       "cdbpLocalRealm": cdbpLocalRealm,
       "cdbpRedundancyEnabled": cdbpRedundancyEnabled,
       "cdbpRedundancyInfraState": cdbpRedundancyInfraState,
       "cdbpRedundancyLastSwitchover": cdbpRedundancyLastSwitchover,
       "cdbpLocalApplTable": cdbpLocalApplTable,
       "cdbpLocalApplEntry": cdbpLocalApplEntry,
       "cdbpLocalApplIndex": cdbpLocalApplIndex,
       "cdbpLocalApplStorageType": cdbpLocalApplStorageType,
       "cdbpLocalApplRowStatus": cdbpLocalApplRowStatus,
       "cdbpLocalVendorTable": cdbpLocalVendorTable,
       "cdbpLocalVendorEntry": cdbpLocalVendorEntry,
       "cdbpLocalVendorIndex": cdbpLocalVendorIndex,
       "cdbpLocalVendorId": cdbpLocalVendorId,
       "cdbpLocalVendorStorageType": cdbpLocalVendorStorageType,
       "cdbpLocalVendorRowStatus": cdbpLocalVendorRowStatus,
       "cdbpAppAdvToPeerTable": cdbpAppAdvToPeerTable,
       "cdbpAppAdvToPeerEntry": cdbpAppAdvToPeerEntry,
       "cdbpAppAdvToPeerVendorId": cdbpAppAdvToPeerVendorId,
       "cdbpAppAdvToPeerIndex": cdbpAppAdvToPeerIndex,
       "cdbpAppAdvToPeerServices": cdbpAppAdvToPeerServices,
       "cdbpAppAdvToPeerStorageType": cdbpAppAdvToPeerStorageType,
       "cdbpAppAdvToPeerRowStatus": cdbpAppAdvToPeerRowStatus,
       "cdbpLocalStats": cdbpLocalStats,
       "cdbpLocalStatsTotalPacketsIn": cdbpLocalStatsTotalPacketsIn,
       "cdbpLocalStatsTotalPacketsOut": cdbpLocalStatsTotalPacketsOut,
       "cdbpLocalStatsTotalUpTime": cdbpLocalStatsTotalUpTime,
       "cdbpLocalResetTime": cdbpLocalResetTime,
       "cdbpLocalConfigReset": cdbpLocalConfigReset,
       "cdbpPeerCfgs": cdbpPeerCfgs,
       "cdbpPeerTable": cdbpPeerTable,
       "cdbpPeerEntry": cdbpPeerEntry,
       "cdbpPeerIndex": cdbpPeerIndex,
       "cdbpPeerId": cdbpPeerId,
       "cdbpPeerPortConnect": cdbpPeerPortConnect,
       "cdbpPeerPortListen": cdbpPeerPortListen,
       "cdbpPeerProtocol": cdbpPeerProtocol,
       "cdbpPeerSecurity": cdbpPeerSecurity,
       "cdbpPeerFirmwareRevision": cdbpPeerFirmwareRevision,
       "cdbpPeerStorageType": cdbpPeerStorageType,
       "cdbpPeerRowStatus": cdbpPeerRowStatus,
       "cdbpPeerIpAddrTable": cdbpPeerIpAddrTable,
       "cdbpPeerIpAddrEntry": cdbpPeerIpAddrEntry,
       "cdbpPeerIpAddressIndex": cdbpPeerIpAddressIndex,
       "cdbpPeerIpAddressType": cdbpPeerIpAddressType,
       "cdbpPeerIpAddress": cdbpPeerIpAddress,
       "cdbpAppAdvFromPeerTable": cdbpAppAdvFromPeerTable,
       "cdbpAppAdvFromPeerEntry": cdbpAppAdvFromPeerEntry,
       "cdbpAppAdvFromPeerVendorId": cdbpAppAdvFromPeerVendorId,
       "cdbpAppAdvFromPeerIndex": cdbpAppAdvFromPeerIndex,
       "cdbpAppAdvFromPeerType": cdbpAppAdvFromPeerType,
       "cdbpPeerVendorTable": cdbpPeerVendorTable,
       "cdbpPeerVendorEntry": cdbpPeerVendorEntry,
       "cdbpPeerVendorIndex": cdbpPeerVendorIndex,
       "cdbpPeerVendorId": cdbpPeerVendorId,
       "cdbpPeerVendorStorageType": cdbpPeerVendorStorageType,
       "cdbpPeerVendorRowStatus": cdbpPeerVendorRowStatus,
       "cdbpPeerStats": cdbpPeerStats,
       "cdbpPeerStatsTable": cdbpPeerStatsTable,
       "cdbpPeerStatsEntry": cdbpPeerStatsEntry,
       "cdbpPeerStatsState": cdbpPeerStatsState,
       "cdbpPeerStatsStateDuration": cdbpPeerStatsStateDuration,
       "cdbpPeerStatsLastDiscCause": cdbpPeerStatsLastDiscCause,
       "cdbpPeerStatsWhoInitDisconnect": cdbpPeerStatsWhoInitDisconnect,
       "cdbpPeerStatsDWCurrentStatus": cdbpPeerStatsDWCurrentStatus,
       "cdbpPeerStatsTimeoutConnAtmpts": cdbpPeerStatsTimeoutConnAtmpts,
       "cdbpPeerStatsASRsIn": cdbpPeerStatsASRsIn,
       "cdbpPeerStatsASRsOut": cdbpPeerStatsASRsOut,
       "cdbpPeerStatsASAsIn": cdbpPeerStatsASAsIn,
       "cdbpPeerStatsASAsOut": cdbpPeerStatsASAsOut,
       "cdbpPeerStatsACRsIn": cdbpPeerStatsACRsIn,
       "cdbpPeerStatsACRsOut": cdbpPeerStatsACRsOut,
       "cdbpPeerStatsACAsIn": cdbpPeerStatsACAsIn,
       "cdbpPeerStatsACAsOut": cdbpPeerStatsACAsOut,
       "cdbpPeerStatsCERsIn": cdbpPeerStatsCERsIn,
       "cdbpPeerStatsCERsOut": cdbpPeerStatsCERsOut,
       "cdbpPeerStatsCEAsIn": cdbpPeerStatsCEAsIn,
       "cdbpPeerStatsCEAsOut": cdbpPeerStatsCEAsOut,
       "cdbpPeerStatsDWRsIn": cdbpPeerStatsDWRsIn,
       "cdbpPeerStatsDWRsOut": cdbpPeerStatsDWRsOut,
       "cdbpPeerStatsDWAsIn": cdbpPeerStatsDWAsIn,
       "cdbpPeerStatsDWAsOut": cdbpPeerStatsDWAsOut,
       "cdbpPeerStatsDPRsIn": cdbpPeerStatsDPRsIn,
       "cdbpPeerStatsDPRsOut": cdbpPeerStatsDPRsOut,
       "cdbpPeerStatsDPAsIn": cdbpPeerStatsDPAsIn,
       "cdbpPeerStatsDPAsOut": cdbpPeerStatsDPAsOut,
       "cdbpPeerStatsRARsIn": cdbpPeerStatsRARsIn,
       "cdbpPeerStatsRARsOut": cdbpPeerStatsRARsOut,
       "cdbpPeerStatsRAAsIn": cdbpPeerStatsRAAsIn,
       "cdbpPeerStatsRAAsOut": cdbpPeerStatsRAAsOut,
       "cdbpPeerStatsSTRsIn": cdbpPeerStatsSTRsIn,
       "cdbpPeerStatsSTRsOut": cdbpPeerStatsSTRsOut,
       "cdbpPeerStatsSTAsIn": cdbpPeerStatsSTAsIn,
       "cdbpPeerStatsSTAsOut": cdbpPeerStatsSTAsOut,
       "cdbpPeerStatsDWReqTimer": cdbpPeerStatsDWReqTimer,
       "cdbpPeerStatsRedirectEvents": cdbpPeerStatsRedirectEvents,
       "cdbpPeerStatsAccDupRequests": cdbpPeerStatsAccDupRequests,
       "cdbpPeerStatsMalformedReqsts": cdbpPeerStatsMalformedReqsts,
       "cdbpPeerStatsAccsNotRecorded": cdbpPeerStatsAccsNotRecorded,
       "cdbpPeerStatsAccRetrans": cdbpPeerStatsAccRetrans,
       "cdbpPeerStatsTotalRetrans": cdbpPeerStatsTotalRetrans,
       "cdbpPeerStatsAccPendReqstsOut": cdbpPeerStatsAccPendReqstsOut,
       "cdbpPeerStatsAccReqstsDropped": cdbpPeerStatsAccReqstsDropped,
       "cdbpPeerStatsHByHDropMessages": cdbpPeerStatsHByHDropMessages,
       "cdbpPeerStatsEToEDupMessages": cdbpPeerStatsEToEDupMessages,
       "cdbpPeerStatsUnknownTypes": cdbpPeerStatsUnknownTypes,
       "cdbpPeerStatsProtocolErrors": cdbpPeerStatsProtocolErrors,
       "cdbpPeerStatsTransientFailures": cdbpPeerStatsTransientFailures,
       "cdbpPeerStatsPermanentFailures": cdbpPeerStatsPermanentFailures,
       "cdbpPeerStatsTransportDown": cdbpPeerStatsTransportDown,
       "cdbpRealmCfgs": cdbpRealmCfgs,
       "cdbpRealmKnownPeersTable": cdbpRealmKnownPeersTable,
       "cdbpRealmKnownPeersEntry": cdbpRealmKnownPeersEntry,
       "cdbpRealmKnownPeersIndex": cdbpRealmKnownPeersIndex,
       "cdbpRealmKnownPeers": cdbpRealmKnownPeers,
       "cdbpRealmKnownPeersChosen": cdbpRealmKnownPeersChosen,
       "cdbpRealmStats": cdbpRealmStats,
       "cdbpRealmMessageRouteTable": cdbpRealmMessageRouteTable,
       "cdbpRealmMessageRouteEntry": cdbpRealmMessageRouteEntry,
       "cdbpRealmMessageRouteIndex": cdbpRealmMessageRouteIndex,
       "cdbpRealmMessageRouteRealm": cdbpRealmMessageRouteRealm,
       "cdbpRealmMessageRouteApp": cdbpRealmMessageRouteApp,
       "cdbpRealmMessageRouteType": cdbpRealmMessageRouteType,
       "cdbpRealmMessageRouteAction": cdbpRealmMessageRouteAction,
       "cdbpRealmMessageRouteACRsIn": cdbpRealmMessageRouteACRsIn,
       "cdbpRealmMessageRouteACRsOut": cdbpRealmMessageRouteACRsOut,
       "cdbpRealmMessageRouteACAsIn": cdbpRealmMessageRouteACAsIn,
       "cdbpRealmMessageRouteACAsOut": cdbpRealmMessageRouteACAsOut,
       "cdbpRealmMessageRouteRARsIn": cdbpRealmMessageRouteRARsIn,
       "cdbpRealmMessageRouteRARsOut": cdbpRealmMessageRouteRARsOut,
       "cdbpRealmMessageRouteRAAsIn": cdbpRealmMessageRouteRAAsIn,
       "cdbpRealmMessageRouteRAAsOut": cdbpRealmMessageRouteRAAsOut,
       "cdbpRealmMessageRouteSTRsIn": cdbpRealmMessageRouteSTRsIn,
       "cdbpRealmMessageRouteSTRsOut": cdbpRealmMessageRouteSTRsOut,
       "cdbpRealmMessageRouteSTAsIn": cdbpRealmMessageRouteSTAsIn,
       "cdbpRealmMessageRouteSTAsOut": cdbpRealmMessageRouteSTAsOut,
       "cdbpRealmMessageRouteASRsIn": cdbpRealmMessageRouteASRsIn,
       "cdbpRealmMessageRouteASRsOut": cdbpRealmMessageRouteASRsOut,
       "cdbpRealmMessageRouteASAsIn": cdbpRealmMessageRouteASAsIn,
       "cdbpRealmMessageRouteASAsOut": cdbpRealmMessageRouteASAsOut,
       "cdbpRealmMessageRouteAccRetrans": cdbpRealmMessageRouteAccRetrans,
       "cdbpRealmMessageRouteAccDupReqsts": cdbpRealmMessageRouteAccDupReqsts,
       "cdbpRealmMessageRoutePendReqstsOut": cdbpRealmMessageRoutePendReqstsOut,
       "cdbpRealmMessageRouteReqstsDrop": cdbpRealmMessageRouteReqstsDrop,
       "cdbpTrapCfgs": cdbpTrapCfgs,
       "ciscoDiaBaseProtEnableProtocolErrorNotif": ciscoDiaBaseProtEnableProtocolErrorNotif,
       "ciscoDiaBaseProtEnableTransientFailureNotif": ciscoDiaBaseProtEnableTransientFailureNotif,
       "ciscoDiaBaseProtEnablePermanentFailureNotif": ciscoDiaBaseProtEnablePermanentFailureNotif,
       "ciscoDiaBaseProtEnablePeerConnectionDownNotif": ciscoDiaBaseProtEnablePeerConnectionDownNotif,
       "ciscoDiaBaseProtEnablePeerConnectionUpNotif": ciscoDiaBaseProtEnablePeerConnectionUpNotif,
       "ciscoDiameterBasePMIBConform": ciscoDiameterBasePMIBConform,
       "ciscoDiameterBasePMIBCompliances": ciscoDiameterBasePMIBCompliances,
       "ciscoDiameterBasePMIBCompliance": ciscoDiameterBasePMIBCompliance,
       "ciscoDiameterBasePMIBGroups": ciscoDiameterBasePMIBGroups,
       "ciscoDiameterBasePMIBLocalCfgGroup": ciscoDiameterBasePMIBLocalCfgGroup,
       "ciscoDiameterBasePMIBPeerCfgGroup": ciscoDiameterBasePMIBPeerCfgGroup,
       "ciscoDiameterBasePMIBPeerStatsGroup": ciscoDiameterBasePMIBPeerStatsGroup,
       "ciscoDiameterBasePMIBNotificationsGroup": ciscoDiameterBasePMIBNotificationsGroup,
       "ciscoDiameterBasePMIBTrapCfgGroup": ciscoDiameterBasePMIBTrapCfgGroup,
       "ciscoDiameterBasePMIBLocalCfgSkippedGroup": ciscoDiameterBasePMIBLocalCfgSkippedGroup,
       "ciscoDiameterBasePMIBLocalStatsSkippedGroup": ciscoDiameterBasePMIBLocalStatsSkippedGroup,
       "ciscoDiameterBasePMIBPeerCfgSkippedGroup": ciscoDiameterBasePMIBPeerCfgSkippedGroup,
       "ciscoDiameterBasePMIBPeerStatsSkippedGroup": ciscoDiameterBasePMIBPeerStatsSkippedGroup,
       "ciscoDiameterBasePMIBRealmCfgSkippedGroup": ciscoDiameterBasePMIBRealmCfgSkippedGroup,
       "ciscoDiameterBasePMIBRealmStatsSkippedGroup": ciscoDiameterBasePMIBRealmStatsSkippedGroup}
)
