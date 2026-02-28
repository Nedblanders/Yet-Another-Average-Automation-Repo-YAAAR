# SNMP MIB module (NHRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\NHRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:53:42 2026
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

(AddressFamilyNumbers,) = mibBuilder.importSymbols(
    "IANA-ADDRESS-FAMILY-NUMBERS-MIB",
    "AddressFamilyNumbers")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

nhrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 71)
)
if mibBuilder.loadTexts:
    nhrpMIB.setRevisions(
        ("1999-08-26 00:00",)
    )
if mibBuilder.loadTexts:
    nhrpMIB.setLastUpdated("9908260000Z")
if mibBuilder.loadTexts:
    nhrpMIB.setOrganization("Internetworking Over NBMA (ion) Working Group")
if mibBuilder.loadTexts:
    nhrpMIB.setContactInfo("Maria Greene (maria@xedia.com) Contractor Joan Cucchiara (joan@ironbridgenetworks.com) IronBridge Networks James V. Luciani (luciani@baynetworks.com) Bay Networks")
if mibBuilder.loadTexts:
    nhrpMIB.setDescription("This MIB contains managed object definitions for the Next Hop Resolution Procol, NHRP, as defined in RFC 2332 [17].")


# Types definitions


# TEXTUAL-CONVENTIONS



class NhrpGenAddr(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )

    if mibBuilder.loadTexts:
        description = "The value of an internetwork layer or NBMA address."


# MIB Managed Objects in the order of their OIDs

_NhrpObjects_ObjectIdentity = ObjectIdentity
nhrpObjects = _NhrpObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 1)
)
_NhrpGeneralObjects_ObjectIdentity = ObjectIdentity
nhrpGeneralObjects = _NhrpGeneralObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 1, 1)
)
_NhrpNextIndex_Type = Unsigned32
_NhrpNextIndex_Object = MibScalar
nhrpNextIndex = _NhrpNextIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 1),
    _NhrpNextIndex_Type()
)
nhrpNextIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpNextIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpNextIndex.setDescription("This scalar is used for creating rows in the nhrpClientTable and the nhrpServerTable. The value of this variable is a currently unused value for nhrpClientIndex and nhrpServerIndex. The value returned when reading this variable must be unique for the NHC's and NHS's indices associated with this row. Subsequent attempts to read this variable must return different values. NOTE: this object exists in the General Group because it is to be used in establishing rows in the nhrpClientTable and the nhrpServerTable. In other words, the value retrieved from this object could become the value of nhrpClientIndex and nhprServerIndex. In the situation of an agent re-initialization the value of this object must be saved in non-volatile storage. This variable will return the special value 0 if no new rows can be created.")
_NhrpCacheTable_Object = MibTable
nhrpCacheTable = _NhrpCacheTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2)
)
if mibBuilder.loadTexts:
    nhrpCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheTable.setDescription("This table contains mappings between internetwork layer addresses and NBMA subnetwork layer addresses.")
_NhrpCacheEntry_Object = MibTableRow
nhrpCacheEntry = _NhrpCacheEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1)
)
nhrpCacheEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpCacheInternetworkAddrType"),
    (0, "NHRP-MIB", "nhrpCacheInternetworkAddr"),
    (0, "IF-MIB", "ifIndex"),
    (0, "NHRP-MIB", "nhrpCacheIndex"),
)
if mibBuilder.loadTexts:
    nhrpCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheEntry.setDescription("A cached mapping between an internetwork layer address and an NBMA address. Entries can be created by the network administrator using the nhrpCacheRowStatus column, or they may be added dynamically based on protocol operation (including NHRP, SCSP, and others, such as ATMARP). When created based by NHRP protocol operations this entry is largely based on contents contained in the Client Information Entry (CIE). Zero or more Client Information Entries (CIEs) may be included in the NHRP Packet. For a complete description of the CIE, refer to Section 5.2.0.1 of RFC 2332 [17].")
_NhrpCacheInternetworkAddrType_Type = AddressFamilyNumbers
_NhrpCacheInternetworkAddrType_Object = MibTableColumn
nhrpCacheInternetworkAddrType = _NhrpCacheInternetworkAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 1),
    _NhrpCacheInternetworkAddrType_Type()
)
nhrpCacheInternetworkAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpCacheInternetworkAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheInternetworkAddrType.setDescription("The internetwork layer address type of this Next Hop Resolution Cache entry. The value of this object indicates how to interpret the values of nhrpCacheInternetworkAddr and nhrpCacheNextHopInternetworkAddr.")
_NhrpCacheInternetworkAddr_Type = NhrpGenAddr
_NhrpCacheInternetworkAddr_Object = MibTableColumn
nhrpCacheInternetworkAddr = _NhrpCacheInternetworkAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 2),
    _NhrpCacheInternetworkAddr_Type()
)
nhrpCacheInternetworkAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpCacheInternetworkAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheInternetworkAddr.setDescription("The value of the internetwork address of the destination.")


class _NhrpCacheIndex_Type(Unsigned32):
    """Custom type nhrpCacheIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpCacheIndex_Type.__name__ = "Unsigned32"
_NhrpCacheIndex_Object = MibTableColumn
nhrpCacheIndex = _NhrpCacheIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 3),
    _NhrpCacheIndex_Type()
)
nhrpCacheIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpCacheIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheIndex.setDescription("An identifier for this entry that has local significance within the scope of the General Group. This identifier is used here to uniquely identify this row, and also used in the 'nhrpPurgeTable' for the value of the 'nhrpPurgeCacheIdentifier'.")


class _NhrpCachePrefixLength_Type(Integer32):
    """Custom type nhrpCachePrefixLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_NhrpCachePrefixLength_Type.__name__ = "Integer32"
_NhrpCachePrefixLength_Object = MibTableColumn
nhrpCachePrefixLength = _NhrpCachePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 4),
    _NhrpCachePrefixLength_Type()
)
nhrpCachePrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpCachePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCachePrefixLength.setDescription("The number of bits that define the internetwork layer prefix associated with the nhrpCacheInternetworkAddr.")
_NhrpCacheNextHopInternetworkAddr_Type = NhrpGenAddr
_NhrpCacheNextHopInternetworkAddr_Object = MibTableColumn
nhrpCacheNextHopInternetworkAddr = _NhrpCacheNextHopInternetworkAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 5),
    _NhrpCacheNextHopInternetworkAddr_Type()
)
nhrpCacheNextHopInternetworkAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheNextHopInternetworkAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheNextHopInternetworkAddr.setDescription("The value of the internetwork address of the next hop.")
_NhrpCacheNbmaAddrType_Type = AddressFamilyNumbers
_NhrpCacheNbmaAddrType_Object = MibTableColumn
nhrpCacheNbmaAddrType = _NhrpCacheNbmaAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 6),
    _NhrpCacheNbmaAddrType_Type()
)
nhrpCacheNbmaAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheNbmaAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheNbmaAddrType.setDescription("The NBMA address type. The value of this object indicates how to interpret the values of nhrpCacheNbmaAddr and nhrpCacheNbmaSubaddr.")
_NhrpCacheNbmaAddr_Type = NhrpGenAddr
_NhrpCacheNbmaAddr_Object = MibTableColumn
nhrpCacheNbmaAddr = _NhrpCacheNbmaAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 7),
    _NhrpCacheNbmaAddr_Type()
)
nhrpCacheNbmaAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheNbmaAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheNbmaAddr.setDescription("The value of the NBMA subnetwork address of the next hop.")
_NhrpCacheNbmaSubaddr_Type = NhrpGenAddr
_NhrpCacheNbmaSubaddr_Object = MibTableColumn
nhrpCacheNbmaSubaddr = _NhrpCacheNbmaSubaddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 8),
    _NhrpCacheNbmaSubaddr_Type()
)
nhrpCacheNbmaSubaddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheNbmaSubaddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheNbmaSubaddr.setDescription("The value of the NBMA subaddress of the next hop. If there is no subaddress concept for the NBMA address family, this value will be a zero-length OCTET STRING.")


class _NhrpCacheType_Type(Integer32):
    """Custom type nhrpCacheType based on Integer32"""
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
        *(("other", 1),
          ("register", 2),
          ("resolveAuthoritative", 3),
          ("resoveNonauthoritative", 4),
          ("transit", 5),
          ("administrativelyAdded", 6),
          ("atmarp", 7),
          ("scsp", 8))
    )


_NhrpCacheType_Type.__name__ = "Integer32"
_NhrpCacheType_Object = MibTableColumn
nhrpCacheType = _NhrpCacheType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 9),
    _NhrpCacheType_Type()
)
nhrpCacheType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheType.setDescription("An indication of how this cache entry was created. The values are: 'other(1)' The entry was added by some other means. 'register(2)' In a server, added based on a client registration. 'resolveAuthoritative(3)' In a client, added based on receiving an Authoritative NHRP Resolution Reply. 'resolveNonauthoritative(4)' In a client, added based on receiving a Nonauthoritative NHRP Resolution Reply. 'transit(5)' In a transit server, added by examining a forwarded NHRP packet. 'administrativelyAdded(6)' In a client or server, manually added by the administrator. The StorageType of this entry is reflected in 'nhrpCacheStorageType'. 'atmarp(7)' The entry was added due to an ATMARP. 'scsp(8)' The entry was added due to SCSP. When the entry is under creation using the nhrpCacheRowStatus column, the only value that can be specified by the administrator is 'administrativelyAdded'. Attempting to set any other value will cause an 'inconsistentValue' error. The value cannot be modified once the entry is active.")


class _NhrpCacheState_Type(Integer32):
    """Custom type nhrpCacheState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("incomplete", 1),
          ("ackReply", 2),
          ("nakReply", 3))
    )


_NhrpCacheState_Type.__name__ = "Integer32"
_NhrpCacheState_Object = MibTableColumn
nhrpCacheState = _NhrpCacheState_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 10),
    _NhrpCacheState_Type()
)
nhrpCacheState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpCacheState.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheState.setDescription("An indication of the state of this entry. The values are: 'incomplete(1)' The client has sent a NHRP Resolution Request but has not yet received the NHRP Resolution Reply. 'ackReply(2)' For a client or server, this is a cached valid mapping. 'nakReply(3)' For a client or server, this is a cached NAK mapping.")
_NhrpCacheHoldingTimeValid_Type = TruthValue
_NhrpCacheHoldingTimeValid_Object = MibTableColumn
nhrpCacheHoldingTimeValid = _NhrpCacheHoldingTimeValid_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 11),
    _NhrpCacheHoldingTimeValid_Type()
)
nhrpCacheHoldingTimeValid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpCacheHoldingTimeValid.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheHoldingTimeValid.setDescription("True(1) is returned if the value of 'nhrpCacheType' is not 'administrativelyAdded'. Since the value of 'nhrpCacheType' was not configured by a user, the value of 'nhrpCacheHoldingTime' is considered valid. In other words, the value of 'nhrpCacheHoldingTime' represents the Holding Time for the cache Entry. If 'nhrpCacheType has been configured by a user, (i.e. the value of 'nhrpCacheType' is 'administrativelyAdded') then false(2) will be returned. This indicates that the value of 'nhrpCacheHoldingTime' is undefined because this row could possibly be backed up in nonvolatile storage.")


class _NhrpCacheHoldingTime_Type(Unsigned32):
    """Custom type nhrpCacheHoldingTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpCacheHoldingTime_Type.__name__ = "Unsigned32"
_NhrpCacheHoldingTime_Object = MibTableColumn
nhrpCacheHoldingTime = _NhrpCacheHoldingTime_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 12),
    _NhrpCacheHoldingTime_Type()
)
nhrpCacheHoldingTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpCacheHoldingTime.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheHoldingTime.setUnits("seconds")
if mibBuilder.loadTexts:
    nhrpCacheHoldingTime.setDescription("If the value of 'nhrpCacheHoldingTimeValid is true(1) then this object represents the number of seconds that the cache entry will remain in this table. When this value reaches 0 (zero) the row should be deleted. If the value of 'nhrpCacheHoldingTimeValid is false(2) then this object is undefined.")


class _NhrpCacheNegotiatedMtu_Type(Integer32):
    """Custom type nhrpCacheNegotiatedMtu based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpCacheNegotiatedMtu_Type.__name__ = "Integer32"
_NhrpCacheNegotiatedMtu_Object = MibTableColumn
nhrpCacheNegotiatedMtu = _NhrpCacheNegotiatedMtu_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 13),
    _NhrpCacheNegotiatedMtu_Type()
)
nhrpCacheNegotiatedMtu.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpCacheNegotiatedMtu.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheNegotiatedMtu.setDescription("The maximum transmission unit (MTU) that was negotiated or registered for this entity. In other words, this is the actual MTU being used.")


class _NhrpCachePreference_Type(Integer32):
    """Custom type nhrpCachePreference based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_NhrpCachePreference_Type.__name__ = "Integer32"
_NhrpCachePreference_Object = MibTableColumn
nhrpCachePreference = _NhrpCachePreference_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 14),
    _NhrpCachePreference_Type()
)
nhrpCachePreference.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCachePreference.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCachePreference.setReference("Section 5.2.0.1 Mandatory Part Format, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpCachePreference.setDescription("An object which reflects the Preference value of the Client Information Entry (CIE). Zero or more Client Information Entries (CIEs) may be included in the NHRP Packet. One of the fields in the CIE is the Preference. For a complete description of the CIE, refer to Section 5.2.0.1 of RFC 2332 [17].")


class _NhrpCacheStorageType_Type(StorageType):
    """Custom type nhrpCacheStorageType based on StorageType"""
    defaultValue = 3


_NhrpCacheStorageType_Type.__name__ = "StorageType"
_NhrpCacheStorageType_Object = MibTableColumn
nhrpCacheStorageType = _NhrpCacheStorageType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 15),
    _NhrpCacheStorageType_Type()
)
nhrpCacheStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheStorageType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheStorageType.setDescription("This value only has meaning when the 'nhrpCacheType' has the value of 'administrativelyAdded'. When the row is created due to being 'administrativelyAdded', this object reflects whether this row is kept in volatile storage and lost upon reboot or if this row is backed up by non-volatile or permanent storage. If the value of 'nhrpCacheType' has a value which is not 'administrativelyAdded, then the value of this object is 'other(1)'.")
_NhrpCacheRowStatus_Type = RowStatus
_NhrpCacheRowStatus_Object = MibTableColumn
nhrpCacheRowStatus = _NhrpCacheRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 2, 1, 16),
    _NhrpCacheRowStatus_Type()
)
nhrpCacheRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpCacheRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpCacheRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpPurgeReqTable_Object = MibTable
nhrpPurgeReqTable = _NhrpPurgeReqTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3)
)
if mibBuilder.loadTexts:
    nhrpPurgeReqTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeReqTable.setDescription("This table will track Purge Request Information.")
_NhrpPurgeReqEntry_Object = MibTableRow
nhrpPurgeReqEntry = _NhrpPurgeReqEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1)
)
nhrpPurgeReqEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpPurgeIndex"),
)
if mibBuilder.loadTexts:
    nhrpPurgeReqEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeReqEntry.setDescription("Information regarding a Purge Request.")


class _NhrpPurgeIndex_Type(Unsigned32):
    """Custom type nhrpPurgeIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpPurgeIndex_Type.__name__ = "Unsigned32"
_NhrpPurgeIndex_Object = MibTableColumn
nhrpPurgeIndex = _NhrpPurgeIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1, 1),
    _NhrpPurgeIndex_Type()
)
nhrpPurgeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpPurgeIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeIndex.setDescription("An index for this entry that has local significance within the scope of this table.")


class _NhrpPurgeCacheIdentifier_Type(Unsigned32):
    """Custom type nhrpPurgeCacheIdentifier based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpPurgeCacheIdentifier_Type.__name__ = "Unsigned32"
_NhrpPurgeCacheIdentifier_Object = MibTableColumn
nhrpPurgeCacheIdentifier = _NhrpPurgeCacheIdentifier_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1, 2),
    _NhrpPurgeCacheIdentifier_Type()
)
nhrpPurgeCacheIdentifier.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpPurgeCacheIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeCacheIdentifier.setDescription("This object identifies which row in 'nhrpCacheTable' is being purged. This object should have the same value as the 'nhrpCacheIndex' in the 'nhrpCacheTable'.")


class _NhrpPurgePrefixLength_Type(Integer32):
    """Custom type nhrpPurgePrefixLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_NhrpPurgePrefixLength_Type.__name__ = "Integer32"
_NhrpPurgePrefixLength_Object = MibTableColumn
nhrpPurgePrefixLength = _NhrpPurgePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1, 3),
    _NhrpPurgePrefixLength_Type()
)
nhrpPurgePrefixLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpPurgePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgePrefixLength.setDescription("In the case of NHRP Purge Requests, this specifies the equivalence class of addresses which match the first 'Prefix Length' bit positions of the Client Protocol Address specified in the Client Information Entry (CIE).")
_NhrpPurgeRequestID_Type = Unsigned32
_NhrpPurgeRequestID_Object = MibTableColumn
nhrpPurgeRequestID = _NhrpPurgeRequestID_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1, 4),
    _NhrpPurgeRequestID_Type()
)
nhrpPurgeRequestID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpPurgeRequestID.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeRequestID.setDescription("The Request ID used in the purge request.")
_NhrpPurgeReplyExpected_Type = TruthValue
_NhrpPurgeReplyExpected_Object = MibTableColumn
nhrpPurgeReplyExpected = _NhrpPurgeReplyExpected_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1, 5),
    _NhrpPurgeReplyExpected_Type()
)
nhrpPurgeReplyExpected.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpPurgeReplyExpected.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeReplyExpected.setDescription("An indication of whether this Purge Request has the 'N' Bit cleared (off).")
_NhrpPurgeRowStatus_Type = RowStatus
_NhrpPurgeRowStatus_Object = MibTableColumn
nhrpPurgeRowStatus = _NhrpPurgeRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 1, 3, 1, 6),
    _NhrpPurgeRowStatus_Type()
)
nhrpPurgeRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpPurgeRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpPurgeRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpClientObjects_ObjectIdentity = ObjectIdentity
nhrpClientObjects = _NhrpClientObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 1, 2)
)
_NhrpClientTable_Object = MibTable
nhrpClientTable = _NhrpClientTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1)
)
if mibBuilder.loadTexts:
    nhrpClientTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientTable.setDescription("Information about NHRP clients (NHCs) managed by this agent.")
_NhrpClientEntry_Object = MibTableRow
nhrpClientEntry = _NhrpClientEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1)
)
nhrpClientEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpClientIndex"),
)
if mibBuilder.loadTexts:
    nhrpClientEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientEntry.setDescription("Information about a single NHC.")


class _NhrpClientIndex_Type(Unsigned32):
    """Custom type nhrpClientIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpClientIndex_Type.__name__ = "Unsigned32"
_NhrpClientIndex_Object = MibTableColumn
nhrpClientIndex = _NhrpClientIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 1),
    _NhrpClientIndex_Type()
)
nhrpClientIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpClientIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientIndex.setDescription("An identifier for the NHRP client that is unique within the scope of this agent. The 'nhrpNextIndex' value should be consulted (read), prior to creating a row in this table, and the value returned from reading 'nhrpNextIndex' should be used as this object's value.")
_NhrpClientInternetworkAddrType_Type = AddressFamilyNumbers
_NhrpClientInternetworkAddrType_Object = MibTableColumn
nhrpClientInternetworkAddrType = _NhrpClientInternetworkAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 2),
    _NhrpClientInternetworkAddrType_Type()
)
nhrpClientInternetworkAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientInternetworkAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientInternetworkAddrType.setDescription("The type of the internetwork layer address of this client. This object indicates how the value of nhrpClientInternetworkAddr is to be interpreted.")
_NhrpClientInternetworkAddr_Type = NhrpGenAddr
_NhrpClientInternetworkAddr_Object = MibTableColumn
nhrpClientInternetworkAddr = _NhrpClientInternetworkAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 3),
    _NhrpClientInternetworkAddr_Type()
)
nhrpClientInternetworkAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientInternetworkAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientInternetworkAddr.setDescription("The value of the internetwork layer address of this client.")
_NhrpClientNbmaAddrType_Type = AddressFamilyNumbers
_NhrpClientNbmaAddrType_Object = MibTableColumn
nhrpClientNbmaAddrType = _NhrpClientNbmaAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 4),
    _NhrpClientNbmaAddrType_Type()
)
nhrpClientNbmaAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNbmaAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNbmaAddrType.setDescription("The type of the NBMA subnetwork address of this client. This object indicates how the values of nhrpClientNbmaAddr and nhrpClientNbmaSubaddr are to be interpreted.")
_NhrpClientNbmaAddr_Type = NhrpGenAddr
_NhrpClientNbmaAddr_Object = MibTableColumn
nhrpClientNbmaAddr = _NhrpClientNbmaAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 5),
    _NhrpClientNbmaAddr_Type()
)
nhrpClientNbmaAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNbmaAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNbmaAddr.setDescription("The NBMA subnetwork address of this client.")
_NhrpClientNbmaSubaddr_Type = NhrpGenAddr
_NhrpClientNbmaSubaddr_Object = MibTableColumn
nhrpClientNbmaSubaddr = _NhrpClientNbmaSubaddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 6),
    _NhrpClientNbmaSubaddr_Type()
)
nhrpClientNbmaSubaddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNbmaSubaddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNbmaSubaddr.setDescription("The NBMA subaddress of this client. For NBMA address families without a subaddress concept, this will be a zero-length OCTET STRING.")


class _NhrpClientInitialRequestTimeout_Type(Integer32):
    """Custom type nhrpClientInitialRequestTimeout based on Integer32"""
    defaultValue = 10

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 900),
    )


_NhrpClientInitialRequestTimeout_Type.__name__ = "Integer32"
_NhrpClientInitialRequestTimeout_Object = MibTableColumn
nhrpClientInitialRequestTimeout = _NhrpClientInitialRequestTimeout_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 7),
    _NhrpClientInitialRequestTimeout_Type()
)
nhrpClientInitialRequestTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientInitialRequestTimeout.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientInitialRequestTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    nhrpClientInitialRequestTimeout.setDescription("The number of seconds that the client will wait before timing out an NHRP initial request. This object only has meaning for the initial timeout period.")


class _NhrpClientRegistrationRequestRetries_Type(Integer32):
    """Custom type nhrpClientRegistrationRequestRetries based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpClientRegistrationRequestRetries_Type.__name__ = "Integer32"
_NhrpClientRegistrationRequestRetries_Object = MibTableColumn
nhrpClientRegistrationRequestRetries = _NhrpClientRegistrationRequestRetries_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 8),
    _NhrpClientRegistrationRequestRetries_Type()
)
nhrpClientRegistrationRequestRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientRegistrationRequestRetries.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegistrationRequestRetries.setDescription("The number of times the client will retry the registration request before failure. A value of 0 means don't retry. A value of 65535 means retry forever.")


class _NhrpClientResolutionRequestRetries_Type(Integer32):
    """Custom type nhrpClientResolutionRequestRetries based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpClientResolutionRequestRetries_Type.__name__ = "Integer32"
_NhrpClientResolutionRequestRetries_Object = MibTableColumn
nhrpClientResolutionRequestRetries = _NhrpClientResolutionRequestRetries_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 9),
    _NhrpClientResolutionRequestRetries_Type()
)
nhrpClientResolutionRequestRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientResolutionRequestRetries.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientResolutionRequestRetries.setDescription("The number of times the client will retry the resolution request before failure. A value of 0 means don't retry. A value of 65535 means retry forever.")


class _NhrpClientPurgeRequestRetries_Type(Integer32):
    """Custom type nhrpClientPurgeRequestRetries based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpClientPurgeRequestRetries_Type.__name__ = "Integer32"
_NhrpClientPurgeRequestRetries_Object = MibTableColumn
nhrpClientPurgeRequestRetries = _NhrpClientPurgeRequestRetries_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 10),
    _NhrpClientPurgeRequestRetries_Type()
)
nhrpClientPurgeRequestRetries.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientPurgeRequestRetries.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientPurgeRequestRetries.setDescription("The number of times the client will retry a purge request before failure. A value of 0 means don't retry. A value of 65535 means retry forever.")


class _NhrpClientDefaultMtu_Type(Unsigned32):
    """Custom type nhrpClientDefaultMtu based on Unsigned32"""
    defaultValue = 9180

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpClientDefaultMtu_Type.__name__ = "Unsigned32"
_NhrpClientDefaultMtu_Object = MibTableColumn
nhrpClientDefaultMtu = _NhrpClientDefaultMtu_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 11),
    _NhrpClientDefaultMtu_Type()
)
nhrpClientDefaultMtu.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientDefaultMtu.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientDefaultMtu.setReference("RFC 2225 [25], Classical IP and ARP over ATM, Section 7, DEFAULT VALUE FOR IP MTU OVER ATM AAL5.")
if mibBuilder.loadTexts:
    nhrpClientDefaultMtu.setDescription("The default maximum transmission unit (MTU) of the LIS/LAG which this client should use. This object will be initialized by the agent to the default MTU of the LIS/LAG (which is 9180) unless a different MTU value is specified during creation of this Client.")


class _NhrpClientHoldTime_Type(Unsigned32):
    """Custom type nhrpClientHoldTime based on Unsigned32"""
    defaultValue = 900

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_NhrpClientHoldTime_Type.__name__ = "Unsigned32"
_NhrpClientHoldTime_Object = MibTableColumn
nhrpClientHoldTime = _NhrpClientHoldTime_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 12),
    _NhrpClientHoldTime_Type()
)
nhrpClientHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientHoldTime.setUnits("seconds")
if mibBuilder.loadTexts:
    nhrpClientHoldTime.setDescription("The hold time the client will register.")
_NhrpClientRequestID_Type = Unsigned32
_NhrpClientRequestID_Object = MibTableColumn
nhrpClientRequestID = _NhrpClientRequestID_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 13),
    _NhrpClientRequestID_Type()
)
nhrpClientRequestID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientRequestID.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRequestID.setReference("Section 5.2.3 NHRP Registration Request, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientRequestID.setDescription("The Request ID used to register this client with its server. According to Section 5.2.3 of the NHRP Specification, RFC 2332 [17], the Request ID must be kept in non-volatile storage, so that if an NHC crashes and re-initializes, it will use a different Request ID during the registration process when reregistering with the same NHS.")


class _NhrpClientStorageType_Type(StorageType):
    """Custom type nhrpClientStorageType based on StorageType"""
    defaultValue = 3


_NhrpClientStorageType_Type.__name__ = "StorageType"
_NhrpClientStorageType_Object = MibTableColumn
nhrpClientStorageType = _NhrpClientStorageType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 14),
    _NhrpClientStorageType_Type()
)
nhrpClientStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientStorageType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStorageType.setDescription("This object defines whether this row is kept in volatile storage and lost upon a Client crash or reboot situation, or if this row is backed up by nonvolatile or permanent storage.")
_NhrpClientRowStatus_Type = RowStatus
_NhrpClientRowStatus_Object = MibTableColumn
nhrpClientRowStatus = _NhrpClientRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 1, 1, 15),
    _NhrpClientRowStatus_Type()
)
nhrpClientRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpClientRegistrationTable_Object = MibTable
nhrpClientRegistrationTable = _NhrpClientRegistrationTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 2)
)
if mibBuilder.loadTexts:
    nhrpClientRegistrationTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegistrationTable.setReference("Section 5.2.3 NHRP Registration Request, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientRegistrationTable.setDescription("A table of Registration Request Information that needs to be maintained by the NHCs (clients).")
_NhrpClientRegistrationEntry_Object = MibTableRow
nhrpClientRegistrationEntry = _NhrpClientRegistrationEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 2, 1)
)
nhrpClientRegistrationEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpClientIndex"),
    (0, "NHRP-MIB", "nhrpClientRegIndex"),
)
if mibBuilder.loadTexts:
    nhrpClientRegistrationEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegistrationEntry.setDescription("An NHC needs to maintain registration request information between the NHC and the NHS. An entry in this table represents information for a single registration request.")


class _NhrpClientRegIndex_Type(Unsigned32):
    """Custom type nhrpClientRegIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpClientRegIndex_Type.__name__ = "Unsigned32"
_NhrpClientRegIndex_Object = MibTableColumn
nhrpClientRegIndex = _NhrpClientRegIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 2, 1, 1),
    _NhrpClientRegIndex_Type()
)
nhrpClientRegIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpClientRegIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegIndex.setDescription("An identifier for this entry such that it identifies a specific Registration Request from the NHC represented by the nhrpClientIndex.")


class _NhrpClientRegUniqueness_Type(Integer32):
    """Custom type nhrpClientRegUniqueness based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("requestUnique", 1),
          ("requestNotUnique", 2))
    )


_NhrpClientRegUniqueness_Type.__name__ = "Integer32"
_NhrpClientRegUniqueness_Object = MibTableColumn
nhrpClientRegUniqueness = _NhrpClientRegUniqueness_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 2, 1, 2),
    _NhrpClientRegUniqueness_Type()
)
nhrpClientRegUniqueness.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientRegUniqueness.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegUniqueness.setDescription("The Uniqueness indicator for this Registration Request. If this object has the value of requestUnique(1), then the Uniqueness bit is set in the the NHRP Registration Request represented by this row. The value cannot be changed once the row is created.")


class _NhrpClientRegState_Type(Integer32):
    """Custom type nhrpClientRegState based on Integer32"""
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
          ("registering", 2),
          ("ackRegisterReply", 3),
          ("nakRegisterReply", 4))
    )


_NhrpClientRegState_Type.__name__ = "Integer32"
_NhrpClientRegState_Object = MibTableColumn
nhrpClientRegState = _NhrpClientRegState_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 2, 1, 3),
    _NhrpClientRegState_Type()
)
nhrpClientRegState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientRegState.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegState.setDescription("The registration state of this client. The values are: 'other(1)' The state of the registration request is not one of 'registering', 'ackRegisterReply' or 'nakRegisterReply'. 'registering(2)' A registration request has been issued and a registration reply is expected. 'ackRegisterReply(3)' A positive registration reply has been received. 'nakRegisterReply(4)' The client has received a negative registration reply (NAK).")
_NhrpClientRegRowStatus_Type = RowStatus
_NhrpClientRegRowStatus_Object = MibTableColumn
nhrpClientRegRowStatus = _NhrpClientRegRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 2, 1, 4),
    _NhrpClientRegRowStatus_Type()
)
nhrpClientRegRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientRegRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientRegRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpClientNhsTable_Object = MibTable
nhrpClientNhsTable = _NhrpClientNhsTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3)
)
if mibBuilder.loadTexts:
    nhrpClientNhsTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsTable.setDescription("A table of NHSes that are available for use by this NHC (client). By default, the agent will add an entry to this table that corresponds to the client's default router.")
_NhrpClientNhsEntry_Object = MibTableRow
nhrpClientNhsEntry = _NhrpClientNhsEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1)
)
nhrpClientNhsEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpClientIndex"),
    (0, "NHRP-MIB", "nhrpClientNhsIndex"),
)
if mibBuilder.loadTexts:
    nhrpClientNhsEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsEntry.setDescription("An NHS that may be used by an NHC.")


class _NhrpClientNhsIndex_Type(Unsigned32):
    """Custom type nhrpClientNhsIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpClientNhsIndex_Type.__name__ = "Unsigned32"
_NhrpClientNhsIndex_Object = MibTableColumn
nhrpClientNhsIndex = _NhrpClientNhsIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 1),
    _NhrpClientNhsIndex_Type()
)
nhrpClientNhsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpClientNhsIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsIndex.setDescription("An identifier for an NHS available to an NHC.")
_NhrpClientNhsInternetworkAddrType_Type = AddressFamilyNumbers
_NhrpClientNhsInternetworkAddrType_Object = MibTableColumn
nhrpClientNhsInternetworkAddrType = _NhrpClientNhsInternetworkAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 2),
    _NhrpClientNhsInternetworkAddrType_Type()
)
nhrpClientNhsInternetworkAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNhsInternetworkAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsInternetworkAddrType.setDescription("The type of the internetwork layer address of the NHRP server represented in this entry. This object indicates how the value of nhrpClientNhsInternetworkAddr is to be interpreted.")
_NhrpClientNhsInternetworkAddr_Type = NhrpGenAddr
_NhrpClientNhsInternetworkAddr_Object = MibTableColumn
nhrpClientNhsInternetworkAddr = _NhrpClientNhsInternetworkAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 3),
    _NhrpClientNhsInternetworkAddr_Type()
)
nhrpClientNhsInternetworkAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNhsInternetworkAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsInternetworkAddr.setDescription("The value of the destination internetwork layer address of the NHRP server represented by this entry. If this value is not known, this will be a zero-length OCTET STRING.")
_NhrpClientNhsNbmaAddrType_Type = AddressFamilyNumbers
_NhrpClientNhsNbmaAddrType_Object = MibTableColumn
nhrpClientNhsNbmaAddrType = _NhrpClientNhsNbmaAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 4),
    _NhrpClientNhsNbmaAddrType_Type()
)
nhrpClientNhsNbmaAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNhsNbmaAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsNbmaAddrType.setDescription("The type of the NBMA subnetwork address of the NHRP Server represented by this entry. This object indicates how the values of nhrpClientNhsNbmaAddr and nhrpClientNhsNbmaSubaddr are to be interpreted.")
_NhrpClientNhsNbmaAddr_Type = NhrpGenAddr
_NhrpClientNhsNbmaAddr_Object = MibTableColumn
nhrpClientNhsNbmaAddr = _NhrpClientNhsNbmaAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 5),
    _NhrpClientNhsNbmaAddr_Type()
)
nhrpClientNhsNbmaAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNhsNbmaAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsNbmaAddr.setDescription("The NBMA subnetwork address of the NHS. The type of the address is indicated by the corresponding value of nhrpClientNhsNbmaAddrType.")
_NhrpClientNhsNbmaSubaddr_Type = NhrpGenAddr
_NhrpClientNhsNbmaSubaddr_Object = MibTableColumn
nhrpClientNhsNbmaSubaddr = _NhrpClientNhsNbmaSubaddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 6),
    _NhrpClientNhsNbmaSubaddr_Type()
)
nhrpClientNhsNbmaSubaddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNhsNbmaSubaddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsNbmaSubaddr.setDescription("The NBMA subaddress of the NHS. For NMBA address families that do not have the concept of subaddress, this will be a zero-length OCTET STRING.")
_NhrpClientNhsInUse_Type = TruthValue
_NhrpClientNhsInUse_Object = MibTableColumn
nhrpClientNhsInUse = _NhrpClientNhsInUse_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 7),
    _NhrpClientNhsInUse_Type()
)
nhrpClientNhsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientNhsInUse.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsInUse.setDescription("An indication of whether this NHS is in use by the NHC.")
_NhrpClientNhsRowStatus_Type = RowStatus
_NhrpClientNhsRowStatus_Object = MibTableColumn
nhrpClientNhsRowStatus = _NhrpClientNhsRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 3, 1, 8),
    _NhrpClientNhsRowStatus_Type()
)
nhrpClientNhsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpClientNhsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientNhsRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpClientStatTable_Object = MibTable
nhrpClientStatTable = _NhrpClientStatTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4)
)
if mibBuilder.loadTexts:
    nhrpClientStatTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatTable.setDescription("This table contains statistics collected by NHRP clients.")
_NhrpClientStatEntry_Object = MibTableRow
nhrpClientStatEntry = _NhrpClientStatEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1)
)
nhrpClientStatEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpClientIndex"),
)
if mibBuilder.loadTexts:
    nhrpClientStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatEntry.setDescription("Statistics collected by a NHRP client.")
_NhrpClientStatTxResolveReq_Type = Counter32
_NhrpClientStatTxResolveReq_Object = MibTableColumn
nhrpClientStatTxResolveReq = _NhrpClientStatTxResolveReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 1),
    _NhrpClientStatTxResolveReq_Type()
)
nhrpClientStatTxResolveReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatTxResolveReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatTxResolveReq.setDescription("The number of NHRP Resolution Requests transmitted by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxResolveReplyAck_Type = Counter32
_NhrpClientStatRxResolveReplyAck_Object = MibTableColumn
nhrpClientStatRxResolveReplyAck = _NhrpClientStatRxResolveReplyAck_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 2),
    _NhrpClientStatRxResolveReplyAck_Type()
)
nhrpClientStatRxResolveReplyAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyAck.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyAck.setDescription("The number of positively acknowledged NHRP Resolution Replies received by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxResolveReplyNakProhibited_Type = Counter32
_NhrpClientStatRxResolveReplyNakProhibited_Object = MibTableColumn
nhrpClientStatRxResolveReplyNakProhibited = _NhrpClientStatRxResolveReplyNakProhibited_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 3),
    _NhrpClientStatRxResolveReplyNakProhibited_Type()
)
nhrpClientStatRxResolveReplyNakProhibited.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakProhibited.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakProhibited.setDescription("The number of NAKed NHRP Resolution Replies received by this client that contained the code indicating 'Administratively Prohibited'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxResolveReplyNakInsufResources_Type = Counter32
_NhrpClientStatRxResolveReplyNakInsufResources_Object = MibTableColumn
nhrpClientStatRxResolveReplyNakInsufResources = _NhrpClientStatRxResolveReplyNakInsufResources_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 4),
    _NhrpClientStatRxResolveReplyNakInsufResources_Type()
)
nhrpClientStatRxResolveReplyNakInsufResources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakInsufResources.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakInsufResources.setDescription("The number of NAKed NHRP Resolution Replies received by this client that contained the code indicating 'Insufficient Resources'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxResolveReplyNakNoBinding_Type = Counter32
_NhrpClientStatRxResolveReplyNakNoBinding_Object = MibTableColumn
nhrpClientStatRxResolveReplyNakNoBinding = _NhrpClientStatRxResolveReplyNakNoBinding_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 5),
    _NhrpClientStatRxResolveReplyNakNoBinding_Type()
)
nhrpClientStatRxResolveReplyNakNoBinding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakNoBinding.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakNoBinding.setDescription("The number of NAKed NHRP Resolution Replies received by this client that contained the code indicating 'No Internetworking Layer Address to NBMA Address Binding Exists'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxResolveReplyNakNotUnique_Type = Counter32
_NhrpClientStatRxResolveReplyNakNotUnique_Object = MibTableColumn
nhrpClientStatRxResolveReplyNakNotUnique = _NhrpClientStatRxResolveReplyNakNotUnique_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 6),
    _NhrpClientStatRxResolveReplyNakNotUnique_Type()
)
nhrpClientStatRxResolveReplyNakNotUnique.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakNotUnique.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxResolveReplyNakNotUnique.setDescription("The number of NAKed NHRP Resolution Replies received by this client that contained the code indicating 'Binding Exists But Is Not Unique'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatTxRegisterReq_Type = Counter32
_NhrpClientStatTxRegisterReq_Object = MibTableColumn
nhrpClientStatTxRegisterReq = _NhrpClientStatTxRegisterReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 7),
    _NhrpClientStatTxRegisterReq_Type()
)
nhrpClientStatTxRegisterReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatTxRegisterReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatTxRegisterReq.setDescription("The number of NHRP Registration Requests transmitted by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxRegisterAck_Type = Counter32
_NhrpClientStatRxRegisterAck_Object = MibTableColumn
nhrpClientStatRxRegisterAck = _NhrpClientStatRxRegisterAck_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 8),
    _NhrpClientStatRxRegisterAck_Type()
)
nhrpClientStatRxRegisterAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterAck.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterAck.setDescription("The number of positively acknowledged NHRP Registration Replies received by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxRegisterNakProhibited_Type = Counter32
_NhrpClientStatRxRegisterNakProhibited_Object = MibTableColumn
nhrpClientStatRxRegisterNakProhibited = _NhrpClientStatRxRegisterNakProhibited_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 9),
    _NhrpClientStatRxRegisterNakProhibited_Type()
)
nhrpClientStatRxRegisterNakProhibited.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterNakProhibited.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterNakProhibited.setDescription("The number of NAKed NHRP Registration Replies received by this client that contained the code indicating 'Administratively Prohibited'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxRegisterNakInsufResources_Type = Counter32
_NhrpClientStatRxRegisterNakInsufResources_Object = MibTableColumn
nhrpClientStatRxRegisterNakInsufResources = _NhrpClientStatRxRegisterNakInsufResources_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 10),
    _NhrpClientStatRxRegisterNakInsufResources_Type()
)
nhrpClientStatRxRegisterNakInsufResources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterNakInsufResources.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterNakInsufResources.setDescription("The number of NAKed NHRP Registration Replies received by this client that contained the code indicating 'Insufficient Resources'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxRegisterNakAlreadyReg_Type = Counter32
_NhrpClientStatRxRegisterNakAlreadyReg_Object = MibTableColumn
nhrpClientStatRxRegisterNakAlreadyReg = _NhrpClientStatRxRegisterNakAlreadyReg_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 11),
    _NhrpClientStatRxRegisterNakAlreadyReg_Type()
)
nhrpClientStatRxRegisterNakAlreadyReg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterNakAlreadyReg.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxRegisterNakAlreadyReg.setDescription("The number of NAKed NHRP Registration Replies received by this client that contained the code indicating 'Unique Internetworking Layer Address Already Registered'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxPurgeReq_Type = Counter32
_NhrpClientStatRxPurgeReq_Object = MibTableColumn
nhrpClientStatRxPurgeReq = _NhrpClientStatRxPurgeReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 12),
    _NhrpClientStatRxPurgeReq_Type()
)
nhrpClientStatRxPurgeReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxPurgeReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxPurgeReq.setDescription("The number of NHRP Purge Requests received by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatTxPurgeReq_Type = Counter32
_NhrpClientStatTxPurgeReq_Object = MibTableColumn
nhrpClientStatTxPurgeReq = _NhrpClientStatTxPurgeReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 13),
    _NhrpClientStatTxPurgeReq_Type()
)
nhrpClientStatTxPurgeReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatTxPurgeReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatTxPurgeReq.setDescription("The number of NHRP Purge Requests transmitted by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxPurgeReply_Type = Counter32
_NhrpClientStatRxPurgeReply_Object = MibTableColumn
nhrpClientStatRxPurgeReply = _NhrpClientStatRxPurgeReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 14),
    _NhrpClientStatRxPurgeReply_Type()
)
nhrpClientStatRxPurgeReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxPurgeReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxPurgeReply.setDescription("The number of NHRP Purge Replies received by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatTxPurgeReply_Type = Counter32
_NhrpClientStatTxPurgeReply_Object = MibTableColumn
nhrpClientStatTxPurgeReply = _NhrpClientStatTxPurgeReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 15),
    _NhrpClientStatTxPurgeReply_Type()
)
nhrpClientStatTxPurgeReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatTxPurgeReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatTxPurgeReply.setDescription("The number of NHRP Purge Replies transmitted by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatTxErrorIndication_Type = Counter32
_NhrpClientStatTxErrorIndication_Object = MibTableColumn
nhrpClientStatTxErrorIndication = _NhrpClientStatTxErrorIndication_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 16),
    _NhrpClientStatTxErrorIndication_Type()
)
nhrpClientStatTxErrorIndication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatTxErrorIndication.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatTxErrorIndication.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatTxErrorIndication.setDescription("The number of NHRP Error Indication packets transmitted by this client. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrUnrecognizedExtension_Type = Counter32
_NhrpClientStatRxErrUnrecognizedExtension_Object = MibTableColumn
nhrpClientStatRxErrUnrecognizedExtension = _NhrpClientStatRxErrUnrecognizedExtension_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 17),
    _NhrpClientStatRxErrUnrecognizedExtension_Type()
)
nhrpClientStatRxErrUnrecognizedExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrUnrecognizedExtension.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrUnrecognizedExtension.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrUnrecognizedExtension.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'Unrecognized Extension'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrLoopDetected_Type = Counter32
_NhrpClientStatRxErrLoopDetected_Object = MibTableColumn
nhrpClientStatRxErrLoopDetected = _NhrpClientStatRxErrLoopDetected_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 18),
    _NhrpClientStatRxErrLoopDetected_Type()
)
nhrpClientStatRxErrLoopDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrLoopDetected.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrLoopDetected.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrLoopDetected.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'NHRP Loop Detected'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrProtoAddrUnreachable_Type = Counter32
_NhrpClientStatRxErrProtoAddrUnreachable_Object = MibTableColumn
nhrpClientStatRxErrProtoAddrUnreachable = _NhrpClientStatRxErrProtoAddrUnreachable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 19),
    _NhrpClientStatRxErrProtoAddrUnreachable_Type()
)
nhrpClientStatRxErrProtoAddrUnreachable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrProtoAddrUnreachable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrProtoAddrUnreachable.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrProtoAddrUnreachable.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'Protocol Address Unreachable'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrProtoError_Type = Counter32
_NhrpClientStatRxErrProtoError_Object = MibTableColumn
nhrpClientStatRxErrProtoError = _NhrpClientStatRxErrProtoError_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 20),
    _NhrpClientStatRxErrProtoError_Type()
)
nhrpClientStatRxErrProtoError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrProtoError.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrProtoError.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrProtoError.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'Protocol Error'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrSduSizeExceeded_Type = Counter32
_NhrpClientStatRxErrSduSizeExceeded_Object = MibTableColumn
nhrpClientStatRxErrSduSizeExceeded = _NhrpClientStatRxErrSduSizeExceeded_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 21),
    _NhrpClientStatRxErrSduSizeExceeded_Type()
)
nhrpClientStatRxErrSduSizeExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrSduSizeExceeded.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrSduSizeExceeded.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrSduSizeExceeded.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'NHRP SDU Size Exceeded'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrInvalidExtension_Type = Counter32
_NhrpClientStatRxErrInvalidExtension_Object = MibTableColumn
nhrpClientStatRxErrInvalidExtension = _NhrpClientStatRxErrInvalidExtension_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 22),
    _NhrpClientStatRxErrInvalidExtension_Type()
)
nhrpClientStatRxErrInvalidExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrInvalidExtension.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrInvalidExtension.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrInvalidExtension.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'Invalid Extension'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrAuthenticationFailure_Type = Counter32
_NhrpClientStatRxErrAuthenticationFailure_Object = MibTableColumn
nhrpClientStatRxErrAuthenticationFailure = _NhrpClientStatRxErrAuthenticationFailure_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 23),
    _NhrpClientStatRxErrAuthenticationFailure_Type()
)
nhrpClientStatRxErrAuthenticationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrAuthenticationFailure.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrAuthenticationFailure.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrAuthenticationFailure.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'Authentication Failure'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatRxErrHopCountExceeded_Type = Counter32
_NhrpClientStatRxErrHopCountExceeded_Object = MibTableColumn
nhrpClientStatRxErrHopCountExceeded = _NhrpClientStatRxErrHopCountExceeded_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 24),
    _NhrpClientStatRxErrHopCountExceeded_Type()
)
nhrpClientStatRxErrHopCountExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrHopCountExceeded.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrHopCountExceeded.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpClientStatRxErrHopCountExceeded.setDescription("The number of NHRP Error Indication packets received by this client with the error code 'Hop Count Exceeded'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Client re-initialization and at other times as indicated by the value of nhrpClientStatDiscontinuityTime.")
_NhrpClientStatDiscontinuityTime_Type = TimeStamp
_NhrpClientStatDiscontinuityTime_Object = MibTableColumn
nhrpClientStatDiscontinuityTime = _NhrpClientStatDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 2, 4, 1, 25),
    _NhrpClientStatDiscontinuityTime_Type()
)
nhrpClientStatDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpClientStatDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientStatDiscontinuityTime.setReference("RFC 2233 [18].")
if mibBuilder.loadTexts:
    nhrpClientStatDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this Client's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem or the NHRP Client re-initialization associated with this entry, then this object contains a zero value.")
_NhrpServerObjects_ObjectIdentity = ObjectIdentity
nhrpServerObjects = _NhrpServerObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 1, 3)
)
_NhrpServerTable_Object = MibTable
nhrpServerTable = _NhrpServerTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1)
)
if mibBuilder.loadTexts:
    nhrpServerTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerTable.setDescription("This table contains information for a set of NHSes associated with this agent.")
_NhrpServerEntry_Object = MibTableRow
nhrpServerEntry = _NhrpServerEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1)
)
nhrpServerEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpServerIndex"),
)
if mibBuilder.loadTexts:
    nhrpServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerEntry.setDescription("Information about a single NHS.")


class _NhrpServerIndex_Type(Unsigned32):
    """Custom type nhrpServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpServerIndex_Type.__name__ = "Unsigned32"
_NhrpServerIndex_Object = MibTableColumn
nhrpServerIndex = _NhrpServerIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 1),
    _NhrpServerIndex_Type()
)
nhrpServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerIndex.setDescription("An identifier for the server that is unique within the scope of this agent.")
_NhrpServerInternetworkAddrType_Type = AddressFamilyNumbers
_NhrpServerInternetworkAddrType_Object = MibTableColumn
nhrpServerInternetworkAddrType = _NhrpServerInternetworkAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 2),
    _NhrpServerInternetworkAddrType_Type()
)
nhrpServerInternetworkAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerInternetworkAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerInternetworkAddrType.setDescription("The type of the internetwork layer address of this server. This object is used to interpret the value of nhrpServerInternetworkAddr.")
_NhrpServerInternetworkAddr_Type = NhrpGenAddr
_NhrpServerInternetworkAddr_Object = MibTableColumn
nhrpServerInternetworkAddr = _NhrpServerInternetworkAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 3),
    _NhrpServerInternetworkAddr_Type()
)
nhrpServerInternetworkAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerInternetworkAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerInternetworkAddr.setDescription("The value of the internetwork layer address of this server.")
_NhrpServerNbmaAddrType_Type = AddressFamilyNumbers
_NhrpServerNbmaAddrType_Object = MibTableColumn
nhrpServerNbmaAddrType = _NhrpServerNbmaAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 4),
    _NhrpServerNbmaAddrType_Type()
)
nhrpServerNbmaAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNbmaAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNbmaAddrType.setDescription("The type of the NBMA subnetwork address of this server. This object is used to interpret the value of nhrpServerNbmaAddr.")
_NhrpServerNbmaAddr_Type = NhrpGenAddr
_NhrpServerNbmaAddr_Object = MibTableColumn
nhrpServerNbmaAddr = _NhrpServerNbmaAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 5),
    _NhrpServerNbmaAddr_Type()
)
nhrpServerNbmaAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNbmaAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNbmaAddr.setDescription("The value of the NBMA subnetwork address of this server.")
_NhrpServerNbmaSubaddr_Type = NhrpGenAddr
_NhrpServerNbmaSubaddr_Object = MibTableColumn
nhrpServerNbmaSubaddr = _NhrpServerNbmaSubaddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 6),
    _NhrpServerNbmaSubaddr_Type()
)
nhrpServerNbmaSubaddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNbmaSubaddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNbmaSubaddr.setDescription("The value of the NBMA subaddress of this server. For NBMA address families without a subaddress concept, this will be a zero-length OCTET STRING.")


class _NhrpServerStorageType_Type(StorageType):
    """Custom type nhrpServerStorageType based on StorageType"""
    defaultValue = 3


_NhrpServerStorageType_Type.__name__ = "StorageType"
_NhrpServerStorageType_Object = MibTableColumn
nhrpServerStorageType = _NhrpServerStorageType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 7),
    _NhrpServerStorageType_Type()
)
nhrpServerStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerStorageType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStorageType.setDescription("This object defines whether this row is kept in volatile storage and lost upon a Server crash or reboot situation, or if this row is backed up by nonvolatile or permanent storage.")
_NhrpServerRowStatus_Type = RowStatus
_NhrpServerRowStatus_Object = MibTableColumn
nhrpServerRowStatus = _NhrpServerRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 1, 1, 8),
    _NhrpServerRowStatus_Type()
)
nhrpServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpServerCacheTable_Object = MibTable
nhrpServerCacheTable = _NhrpServerCacheTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 2)
)
if mibBuilder.loadTexts:
    nhrpServerCacheTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerCacheTable.setDescription("This table extends the nhrpCacheTable for NHSes. If the nhrpCacheTable has a row added due to an NHS or based on information regarding an NHS then a row is also added in this table. The rows in this table will be created when rows in the nhrpCacheTable are created. However, there may be rows created in the nhrpCacheTable which do not have corresponding rows in this table. For example, if the nhrpCacheTable has a row added due to a Next Hop Client which is co-resident on the same device as the NHS, a row will not be added to this table.")
_NhrpServerCacheEntry_Object = MibTableRow
nhrpServerCacheEntry = _NhrpServerCacheEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 2, 1)
)
nhrpServerCacheEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpCacheInternetworkAddrType"),
    (0, "NHRP-MIB", "nhrpCacheInternetworkAddr"),
    (0, "IF-MIB", "ifIndex"),
    (0, "NHRP-MIB", "nhrpCacheIndex"),
)
if mibBuilder.loadTexts:
    nhrpServerCacheEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerCacheEntry.setDescription("Additional information kept by a NHS for a relevant Next Hop Resolution Cache entry.")
_NhrpServerCacheAuthoritative_Type = TruthValue
_NhrpServerCacheAuthoritative_Object = MibTableColumn
nhrpServerCacheAuthoritative = _NhrpServerCacheAuthoritative_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 2, 1, 1),
    _NhrpServerCacheAuthoritative_Type()
)
nhrpServerCacheAuthoritative.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerCacheAuthoritative.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerCacheAuthoritative.setDescription("An indication of whether this cache entry is authoritative, which means the entry was added because of a direct registration request with this server or by Server Cache Synchronization Protocol (SCSP) from an authoritative source.")
_NhrpServerCacheUniqueness_Type = TruthValue
_NhrpServerCacheUniqueness_Object = MibTableColumn
nhrpServerCacheUniqueness = _NhrpServerCacheUniqueness_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 2, 1, 2),
    _NhrpServerCacheUniqueness_Type()
)
nhrpServerCacheUniqueness.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerCacheUniqueness.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerCacheUniqueness.setDescription("The Uniqueness indicator for this cache entry used in duplicate address detection. This value cannot be changed after the entry is active.")
_NhrpServerNhcTable_Object = MibTable
nhrpServerNhcTable = _NhrpServerNhcTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3)
)
if mibBuilder.loadTexts:
    nhrpServerNhcTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcTable.setReference("Section 4 Configuration (Next Hop Servers), RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerNhcTable.setDescription("A table of NHCs that are available for use by this NHS (Server).")
_NhrpServerNhcEntry_Object = MibTableRow
nhrpServerNhcEntry = _NhrpServerNhcEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1)
)
nhrpServerNhcEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpServerIndex"),
    (0, "NHRP-MIB", "nhrpServerNhcIndex"),
)
if mibBuilder.loadTexts:
    nhrpServerNhcEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcEntry.setDescription("An NHC that may be used by an NHS.")


class _NhrpServerNhcIndex_Type(Unsigned32):
    """Custom type nhrpServerNhcIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_NhrpServerNhcIndex_Type.__name__ = "Unsigned32"
_NhrpServerNhcIndex_Object = MibTableColumn
nhrpServerNhcIndex = _NhrpServerNhcIndex_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 1),
    _NhrpServerNhcIndex_Type()
)
nhrpServerNhcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    nhrpServerNhcIndex.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcIndex.setDescription("An identifier for an NHC available to an NHS.")


class _NhrpServerNhcPrefixLength_Type(Integer32):
    """Custom type nhrpServerNhcPrefixLength based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_NhrpServerNhcPrefixLength_Type.__name__ = "Integer32"
_NhrpServerNhcPrefixLength_Object = MibTableColumn
nhrpServerNhcPrefixLength = _NhrpServerNhcPrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 2),
    _NhrpServerNhcPrefixLength_Type()
)
nhrpServerNhcPrefixLength.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcPrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcPrefixLength.setDescription("The number of bits that define the internetwork layer prefix associated with the nhrpServerNhcInternetworkAddr.")
_NhrpServerNhcInternetworkAddrType_Type = AddressFamilyNumbers
_NhrpServerNhcInternetworkAddrType_Object = MibTableColumn
nhrpServerNhcInternetworkAddrType = _NhrpServerNhcInternetworkAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 3),
    _NhrpServerNhcInternetworkAddrType_Type()
)
nhrpServerNhcInternetworkAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcInternetworkAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcInternetworkAddrType.setDescription("The type of the internetwork layer address of the NHRP Client represented in this entry. This object indicates how the value of nhrpServerNhcInternetworkAddr is to be interpreted.")
_NhrpServerNhcInternetworkAddr_Type = NhrpGenAddr
_NhrpServerNhcInternetworkAddr_Object = MibTableColumn
nhrpServerNhcInternetworkAddr = _NhrpServerNhcInternetworkAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 4),
    _NhrpServerNhcInternetworkAddr_Type()
)
nhrpServerNhcInternetworkAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcInternetworkAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcInternetworkAddr.setDescription("The value of the internetwork layer address of the NHRP Client represented by this entry. If this value is not known, this will be a zero-length OCTET STRING.")
_NhrpServerNhcNbmaAddrType_Type = AddressFamilyNumbers
_NhrpServerNhcNbmaAddrType_Object = MibTableColumn
nhrpServerNhcNbmaAddrType = _NhrpServerNhcNbmaAddrType_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 5),
    _NhrpServerNhcNbmaAddrType_Type()
)
nhrpServerNhcNbmaAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcNbmaAddrType.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcNbmaAddrType.setDescription("The type of the NBMA subnetwork address of the NHRP Client represented by this entry. This object indicates how the values of nhrpServerNhcNbmaAddr and nhrpServerNhcNbmaSubaddr are to be interpreted.")
_NhrpServerNhcNbmaAddr_Type = NhrpGenAddr
_NhrpServerNhcNbmaAddr_Object = MibTableColumn
nhrpServerNhcNbmaAddr = _NhrpServerNhcNbmaAddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 6),
    _NhrpServerNhcNbmaAddr_Type()
)
nhrpServerNhcNbmaAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcNbmaAddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcNbmaAddr.setDescription("The NBMA subnetwork address of the NHC. The type of the address is indicated by the corresponding value of nhrpServerNbmaAddrType.")
_NhrpServerNhcNbmaSubaddr_Type = NhrpGenAddr
_NhrpServerNhcNbmaSubaddr_Object = MibTableColumn
nhrpServerNhcNbmaSubaddr = _NhrpServerNhcNbmaSubaddr_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 7),
    _NhrpServerNhcNbmaSubaddr_Type()
)
nhrpServerNhcNbmaSubaddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcNbmaSubaddr.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcNbmaSubaddr.setDescription("The NBMA subaddress of the NHC. For NMBA address familes that do not have the concept of subaddress, this will be a zero-length OCTET STRING.")
_NhrpServerNhcInUse_Type = TruthValue
_NhrpServerNhcInUse_Object = MibTableColumn
nhrpServerNhcInUse = _NhrpServerNhcInUse_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 8),
    _NhrpServerNhcInUse_Type()
)
nhrpServerNhcInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerNhcInUse.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcInUse.setDescription("An indication of whether this NHC is in use by the NHS.")
_NhrpServerNhcRowStatus_Type = RowStatus
_NhrpServerNhcRowStatus_Object = MibTableColumn
nhrpServerNhcRowStatus = _NhrpServerNhcRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 3, 1, 9),
    _NhrpServerNhcRowStatus_Type()
)
nhrpServerNhcRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    nhrpServerNhcRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerNhcRowStatus.setDescription("An object that allows entries in this table to be created and deleted using the RowStatus convention.")
_NhrpServerStatTable_Object = MibTable
nhrpServerStatTable = _NhrpServerStatTable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4)
)
if mibBuilder.loadTexts:
    nhrpServerStatTable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTable.setDescription("Statistics collected by Next Hop Servers.")
_NhrpServerStatEntry_Object = MibTableRow
nhrpServerStatEntry = _NhrpServerStatEntry_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1)
)
nhrpServerStatEntry.setIndexNames(
    (0, "NHRP-MIB", "nhrpServerIndex"),
)
if mibBuilder.loadTexts:
    nhrpServerStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatEntry.setDescription("Statistics for a particular NHS. The statistics are broken into received (Rx), transmitted (Tx) and forwarded (Fw). Forwarded (Fw) would be done by a transit NHS.")
_NhrpServerStatRxResolveReq_Type = Counter32
_NhrpServerStatRxResolveReq_Object = MibTableColumn
nhrpServerStatRxResolveReq = _NhrpServerStatRxResolveReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 1),
    _NhrpServerStatRxResolveReq_Type()
)
nhrpServerStatRxResolveReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxResolveReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxResolveReq.setDescription("The number of NHRP Resolution Requests received by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxResolveReplyAck_Type = Counter32
_NhrpServerStatTxResolveReplyAck_Object = MibTableColumn
nhrpServerStatTxResolveReplyAck = _NhrpServerStatTxResolveReplyAck_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 2),
    _NhrpServerStatTxResolveReplyAck_Type()
)
nhrpServerStatTxResolveReplyAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyAck.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyAck.setDescription("The number of positively acknowledged NHRP Resolution Replies transmitted by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxResolveReplyNakProhibited_Type = Counter32
_NhrpServerStatTxResolveReplyNakProhibited_Object = MibTableColumn
nhrpServerStatTxResolveReplyNakProhibited = _NhrpServerStatTxResolveReplyNakProhibited_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 3),
    _NhrpServerStatTxResolveReplyNakProhibited_Type()
)
nhrpServerStatTxResolveReplyNakProhibited.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakProhibited.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakProhibited.setDescription("The number of NAKed NHRP Resolution Replies transmitted by this server with the code 'Administratively Prohibited'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxResolveReplyNakInsufResources_Type = Counter32
_NhrpServerStatTxResolveReplyNakInsufResources_Object = MibTableColumn
nhrpServerStatTxResolveReplyNakInsufResources = _NhrpServerStatTxResolveReplyNakInsufResources_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 4),
    _NhrpServerStatTxResolveReplyNakInsufResources_Type()
)
nhrpServerStatTxResolveReplyNakInsufResources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakInsufResources.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakInsufResources.setDescription("The number of NAKed NHRP Resolution Replies transmitted by this server with the code 'Insufficient Resources'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxResolveReplyNakNoBinding_Type = Counter32
_NhrpServerStatTxResolveReplyNakNoBinding_Object = MibTableColumn
nhrpServerStatTxResolveReplyNakNoBinding = _NhrpServerStatTxResolveReplyNakNoBinding_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 5),
    _NhrpServerStatTxResolveReplyNakNoBinding_Type()
)
nhrpServerStatTxResolveReplyNakNoBinding.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakNoBinding.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakNoBinding.setDescription("The number of NAKed NHRP Resolution Replies transmitted by this server with the code 'No Internetworking Layer Address to NBMA Address Binding Exists'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxResolveReplyNakNotUnique_Type = Counter32
_NhrpServerStatTxResolveReplyNakNotUnique_Object = MibTableColumn
nhrpServerStatTxResolveReplyNakNotUnique = _NhrpServerStatTxResolveReplyNakNotUnique_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 6),
    _NhrpServerStatTxResolveReplyNakNotUnique_Type()
)
nhrpServerStatTxResolveReplyNakNotUnique.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakNotUnique.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxResolveReplyNakNotUnique.setDescription("The number of NAKed NHRP Resolution Replies transmitted by this server with the code 'Binding Exists But Is Not Unique'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxRegisterReq_Type = Counter32
_NhrpServerStatRxRegisterReq_Object = MibTableColumn
nhrpServerStatRxRegisterReq = _NhrpServerStatRxRegisterReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 7),
    _NhrpServerStatRxRegisterReq_Type()
)
nhrpServerStatRxRegisterReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxRegisterReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxRegisterReq.setDescription("The number of NHRP Registration Requests received by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxRegisterAck_Type = Counter32
_NhrpServerStatTxRegisterAck_Object = MibTableColumn
nhrpServerStatTxRegisterAck = _NhrpServerStatTxRegisterAck_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 8),
    _NhrpServerStatTxRegisterAck_Type()
)
nhrpServerStatTxRegisterAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterAck.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterAck.setDescription("The number of positively acknowledged NHRP Registration Replies transmitted by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxRegisterNakProhibited_Type = Counter32
_NhrpServerStatTxRegisterNakProhibited_Object = MibTableColumn
nhrpServerStatTxRegisterNakProhibited = _NhrpServerStatTxRegisterNakProhibited_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 9),
    _NhrpServerStatTxRegisterNakProhibited_Type()
)
nhrpServerStatTxRegisterNakProhibited.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterNakProhibited.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterNakProhibited.setDescription("The number of NAKed NHRP Registration Replies transmitted by this server with the code 'Administratively Prohibited'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxRegisterNakInsufResources_Type = Counter32
_NhrpServerStatTxRegisterNakInsufResources_Object = MibTableColumn
nhrpServerStatTxRegisterNakInsufResources = _NhrpServerStatTxRegisterNakInsufResources_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 10),
    _NhrpServerStatTxRegisterNakInsufResources_Type()
)
nhrpServerStatTxRegisterNakInsufResources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterNakInsufResources.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterNakInsufResources.setDescription("The number of NAKed NHRP Registration Replies transmitted by this server with the code 'Insufficient Resources'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxRegisterNakAlreadyReg_Type = Counter32
_NhrpServerStatTxRegisterNakAlreadyReg_Object = MibTableColumn
nhrpServerStatTxRegisterNakAlreadyReg = _NhrpServerStatTxRegisterNakAlreadyReg_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 11),
    _NhrpServerStatTxRegisterNakAlreadyReg_Type()
)
nhrpServerStatTxRegisterNakAlreadyReg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterNakAlreadyReg.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxRegisterNakAlreadyReg.setDescription("The number of NAKed NHRP Registration Replies transmitted by this server with the code 'Unique Internetworking Layer Address Already Registered'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxPurgeReq_Type = Counter32
_NhrpServerStatRxPurgeReq_Object = MibTableColumn
nhrpServerStatRxPurgeReq = _NhrpServerStatRxPurgeReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 12),
    _NhrpServerStatRxPurgeReq_Type()
)
nhrpServerStatRxPurgeReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxPurgeReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxPurgeReq.setDescription("The number of NHRP Purge Requests received by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxPurgeReq_Type = Counter32
_NhrpServerStatTxPurgeReq_Object = MibTableColumn
nhrpServerStatTxPurgeReq = _NhrpServerStatTxPurgeReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 13),
    _NhrpServerStatTxPurgeReq_Type()
)
nhrpServerStatTxPurgeReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxPurgeReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxPurgeReq.setDescription("The number of NHRP Purge Requests transmitted by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxPurgeReply_Type = Counter32
_NhrpServerStatRxPurgeReply_Object = MibTableColumn
nhrpServerStatRxPurgeReply = _NhrpServerStatRxPurgeReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 14),
    _NhrpServerStatRxPurgeReply_Type()
)
nhrpServerStatRxPurgeReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxPurgeReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxPurgeReply.setDescription("The number of NHRP Purge Replies received by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxPurgeReply_Type = Counter32
_NhrpServerStatTxPurgeReply_Object = MibTableColumn
nhrpServerStatTxPurgeReply = _NhrpServerStatTxPurgeReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 15),
    _NhrpServerStatTxPurgeReply_Type()
)
nhrpServerStatTxPurgeReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxPurgeReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxPurgeReply.setDescription("The number of NHRP Purge Replies transmitted by this server. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrUnrecognizedExtension_Type = Counter32
_NhrpServerStatRxErrUnrecognizedExtension_Object = MibTableColumn
nhrpServerStatRxErrUnrecognizedExtension = _NhrpServerStatRxErrUnrecognizedExtension_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 16),
    _NhrpServerStatRxErrUnrecognizedExtension_Type()
)
nhrpServerStatRxErrUnrecognizedExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrUnrecognizedExtension.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrUnrecognizedExtension.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrUnrecognizedExtension.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Unrecognized Extension'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrLoopDetected_Type = Counter32
_NhrpServerStatRxErrLoopDetected_Object = MibTableColumn
nhrpServerStatRxErrLoopDetected = _NhrpServerStatRxErrLoopDetected_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 17),
    _NhrpServerStatRxErrLoopDetected_Type()
)
nhrpServerStatRxErrLoopDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrLoopDetected.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrLoopDetected.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrLoopDetected.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'NHRP Loop Detected'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrProtoAddrUnreachable_Type = Counter32
_NhrpServerStatRxErrProtoAddrUnreachable_Object = MibTableColumn
nhrpServerStatRxErrProtoAddrUnreachable = _NhrpServerStatRxErrProtoAddrUnreachable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 18),
    _NhrpServerStatRxErrProtoAddrUnreachable_Type()
)
nhrpServerStatRxErrProtoAddrUnreachable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrProtoAddrUnreachable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrProtoAddrUnreachable.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrProtoAddrUnreachable.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Protocol Address Unreachable'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrProtoError_Type = Counter32
_NhrpServerStatRxErrProtoError_Object = MibTableColumn
nhrpServerStatRxErrProtoError = _NhrpServerStatRxErrProtoError_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 19),
    _NhrpServerStatRxErrProtoError_Type()
)
nhrpServerStatRxErrProtoError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrProtoError.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrProtoError.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrProtoError.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Protocol Error'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrSduSizeExceeded_Type = Counter32
_NhrpServerStatRxErrSduSizeExceeded_Object = MibTableColumn
nhrpServerStatRxErrSduSizeExceeded = _NhrpServerStatRxErrSduSizeExceeded_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 20),
    _NhrpServerStatRxErrSduSizeExceeded_Type()
)
nhrpServerStatRxErrSduSizeExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrSduSizeExceeded.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrSduSizeExceeded.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrSduSizeExceeded.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'NHRP SDU Size Exceeded'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrInvalidExtension_Type = Counter32
_NhrpServerStatRxErrInvalidExtension_Object = MibTableColumn
nhrpServerStatRxErrInvalidExtension = _NhrpServerStatRxErrInvalidExtension_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 21),
    _NhrpServerStatRxErrInvalidExtension_Type()
)
nhrpServerStatRxErrInvalidExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrInvalidExtension.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrInvalidExtension.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrInvalidExtension.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Invalid Extension'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrInvalidResReplyReceived_Type = Counter32
_NhrpServerStatRxErrInvalidResReplyReceived_Object = MibTableColumn
nhrpServerStatRxErrInvalidResReplyReceived = _NhrpServerStatRxErrInvalidResReplyReceived_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 22),
    _NhrpServerStatRxErrInvalidResReplyReceived_Type()
)
nhrpServerStatRxErrInvalidResReplyReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrInvalidResReplyReceived.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrInvalidResReplyReceived.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrInvalidResReplyReceived.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Invalid Resolution Reply Received'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrAuthenticationFailure_Type = Counter32
_NhrpServerStatRxErrAuthenticationFailure_Object = MibTableColumn
nhrpServerStatRxErrAuthenticationFailure = _NhrpServerStatRxErrAuthenticationFailure_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 23),
    _NhrpServerStatRxErrAuthenticationFailure_Type()
)
nhrpServerStatRxErrAuthenticationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrAuthenticationFailure.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrAuthenticationFailure.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrAuthenticationFailure.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Authentication Failure'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatRxErrHopCountExceeded_Type = Counter32
_NhrpServerStatRxErrHopCountExceeded_Object = MibTableColumn
nhrpServerStatRxErrHopCountExceeded = _NhrpServerStatRxErrHopCountExceeded_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 24),
    _NhrpServerStatRxErrHopCountExceeded_Type()
)
nhrpServerStatRxErrHopCountExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrHopCountExceeded.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrHopCountExceeded.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatRxErrHopCountExceeded.setDescription("The number of NHRP Error Indication packets received by this server with the error code 'Hop Count Exceeded'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrUnrecognizedExtension_Type = Counter32
_NhrpServerStatTxErrUnrecognizedExtension_Object = MibTableColumn
nhrpServerStatTxErrUnrecognizedExtension = _NhrpServerStatTxErrUnrecognizedExtension_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 25),
    _NhrpServerStatTxErrUnrecognizedExtension_Type()
)
nhrpServerStatTxErrUnrecognizedExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrUnrecognizedExtension.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrUnrecognizedExtension.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrUnrecognizedExtension.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'Unrecognized Extension'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrLoopDetected_Type = Counter32
_NhrpServerStatTxErrLoopDetected_Object = MibTableColumn
nhrpServerStatTxErrLoopDetected = _NhrpServerStatTxErrLoopDetected_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 26),
    _NhrpServerStatTxErrLoopDetected_Type()
)
nhrpServerStatTxErrLoopDetected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrLoopDetected.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrLoopDetected.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrLoopDetected.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'NHRP Loop Detected'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrProtoAddrUnreachable_Type = Counter32
_NhrpServerStatTxErrProtoAddrUnreachable_Object = MibTableColumn
nhrpServerStatTxErrProtoAddrUnreachable = _NhrpServerStatTxErrProtoAddrUnreachable_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 27),
    _NhrpServerStatTxErrProtoAddrUnreachable_Type()
)
nhrpServerStatTxErrProtoAddrUnreachable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrProtoAddrUnreachable.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrProtoAddrUnreachable.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrProtoAddrUnreachable.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'Protocol Address Unreachable'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrProtoError_Type = Counter32
_NhrpServerStatTxErrProtoError_Object = MibTableColumn
nhrpServerStatTxErrProtoError = _NhrpServerStatTxErrProtoError_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 28),
    _NhrpServerStatTxErrProtoError_Type()
)
nhrpServerStatTxErrProtoError.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrProtoError.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrProtoError.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrProtoError.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'Protocol Error'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrSduSizeExceeded_Type = Counter32
_NhrpServerStatTxErrSduSizeExceeded_Object = MibTableColumn
nhrpServerStatTxErrSduSizeExceeded = _NhrpServerStatTxErrSduSizeExceeded_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 29),
    _NhrpServerStatTxErrSduSizeExceeded_Type()
)
nhrpServerStatTxErrSduSizeExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrSduSizeExceeded.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrSduSizeExceeded.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrSduSizeExceeded.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'NHRP SDU Size Exceeded'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrInvalidExtension_Type = Counter32
_NhrpServerStatTxErrInvalidExtension_Object = MibTableColumn
nhrpServerStatTxErrInvalidExtension = _NhrpServerStatTxErrInvalidExtension_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 30),
    _NhrpServerStatTxErrInvalidExtension_Type()
)
nhrpServerStatTxErrInvalidExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrInvalidExtension.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrInvalidExtension.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrInvalidExtension.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'Invalid Extension'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrAuthenticationFailure_Type = Counter32
_NhrpServerStatTxErrAuthenticationFailure_Object = MibTableColumn
nhrpServerStatTxErrAuthenticationFailure = _NhrpServerStatTxErrAuthenticationFailure_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 31),
    _NhrpServerStatTxErrAuthenticationFailure_Type()
)
nhrpServerStatTxErrAuthenticationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrAuthenticationFailure.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrAuthenticationFailure.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrAuthenticationFailure.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'Authentication Failure'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatTxErrHopCountExceeded_Type = Counter32
_NhrpServerStatTxErrHopCountExceeded_Object = MibTableColumn
nhrpServerStatTxErrHopCountExceeded = _NhrpServerStatTxErrHopCountExceeded_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 32),
    _NhrpServerStatTxErrHopCountExceeded_Type()
)
nhrpServerStatTxErrHopCountExceeded.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrHopCountExceeded.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrHopCountExceeded.setReference("Section 5.2.7 NHRP Error Indication, RFC 2332 [17].")
if mibBuilder.loadTexts:
    nhrpServerStatTxErrHopCountExceeded.setDescription("The number of NHRP Error Indication packets transmitted by this server with the error code 'Hop Count Exceeded'. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwResolveReq_Type = Counter32
_NhrpServerStatFwResolveReq_Object = MibTableColumn
nhrpServerStatFwResolveReq = _NhrpServerStatFwResolveReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 33),
    _NhrpServerStatFwResolveReq_Type()
)
nhrpServerStatFwResolveReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwResolveReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwResolveReq.setDescription("The number of NHRP Resolution Requests forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwResolveReply_Type = Counter32
_NhrpServerStatFwResolveReply_Object = MibTableColumn
nhrpServerStatFwResolveReply = _NhrpServerStatFwResolveReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 34),
    _NhrpServerStatFwResolveReply_Type()
)
nhrpServerStatFwResolveReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwResolveReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwResolveReply.setDescription("The number of NHRP Resolution Replies forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwRegisterReq_Type = Counter32
_NhrpServerStatFwRegisterReq_Object = MibTableColumn
nhrpServerStatFwRegisterReq = _NhrpServerStatFwRegisterReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 35),
    _NhrpServerStatFwRegisterReq_Type()
)
nhrpServerStatFwRegisterReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwRegisterReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwRegisterReq.setDescription("The number of NHRP Registration Requests forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwRegisterReply_Type = Counter32
_NhrpServerStatFwRegisterReply_Object = MibTableColumn
nhrpServerStatFwRegisterReply = _NhrpServerStatFwRegisterReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 36),
    _NhrpServerStatFwRegisterReply_Type()
)
nhrpServerStatFwRegisterReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwRegisterReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwRegisterReply.setDescription("The number of NHRP Registration Replies forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwPurgeReq_Type = Counter32
_NhrpServerStatFwPurgeReq_Object = MibTableColumn
nhrpServerStatFwPurgeReq = _NhrpServerStatFwPurgeReq_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 37),
    _NhrpServerStatFwPurgeReq_Type()
)
nhrpServerStatFwPurgeReq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwPurgeReq.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwPurgeReq.setDescription("The number of NHRP Purge Requests forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwPurgeReply_Type = Counter32
_NhrpServerStatFwPurgeReply_Object = MibTableColumn
nhrpServerStatFwPurgeReply = _NhrpServerStatFwPurgeReply_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 38),
    _NhrpServerStatFwPurgeReply_Type()
)
nhrpServerStatFwPurgeReply.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwPurgeReply.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwPurgeReply.setDescription("The number of NHRP Purge Replies forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatFwErrorIndication_Type = Counter32
_NhrpServerStatFwErrorIndication_Object = MibTableColumn
nhrpServerStatFwErrorIndication = _NhrpServerStatFwErrorIndication_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 39),
    _NhrpServerStatFwErrorIndication_Type()
)
nhrpServerStatFwErrorIndication.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatFwErrorIndication.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatFwErrorIndication.setDescription("The number of NHRP Error Indication packets forwarded by this server acting as a transit NHS. Discontinuities in the value of this counter can occur at re-initialization of the management system, at NHRP Server re-initialization and at other times as indicated by the value of nhrpServerStatDiscontinuityTime.")
_NhrpServerStatDiscontinuityTime_Type = TimeStamp
_NhrpServerStatDiscontinuityTime_Object = MibTableColumn
nhrpServerStatDiscontinuityTime = _NhrpServerStatDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 71, 1, 3, 4, 1, 40),
    _NhrpServerStatDiscontinuityTime_Type()
)
nhrpServerStatDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    nhrpServerStatDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerStatDiscontinuityTime.setReference("RFC 2233 [18].")
if mibBuilder.loadTexts:
    nhrpServerStatDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this Server's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem or the NHRP Server re-initialization associated with this entry, then this object contains a zero value.")
_NhrpConformance_ObjectIdentity = ObjectIdentity
nhrpConformance = _NhrpConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 2)
)
_NhrpCompliances_ObjectIdentity = ObjectIdentity
nhrpCompliances = _NhrpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 2, 1)
)
_NhrpGroups_ObjectIdentity = ObjectIdentity
nhrpGroups = _NhrpGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 71, 2, 2)
)

# Managed Objects groups

nhrpGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 71, 2, 2, 1)
)
nhrpGeneralGroup.setObjects(
      *(("NHRP-MIB", "nhrpNextIndex"),
        ("NHRP-MIB", "nhrpCachePrefixLength"),
        ("NHRP-MIB", "nhrpCacheNextHopInternetworkAddr"),
        ("NHRP-MIB", "nhrpCacheNbmaAddrType"),
        ("NHRP-MIB", "nhrpCacheNbmaAddr"),
        ("NHRP-MIB", "nhrpCacheNbmaSubaddr"),
        ("NHRP-MIB", "nhrpCacheType"),
        ("NHRP-MIB", "nhrpCacheState"),
        ("NHRP-MIB", "nhrpCacheHoldingTimeValid"),
        ("NHRP-MIB", "nhrpCacheHoldingTime"),
        ("NHRP-MIB", "nhrpCacheNegotiatedMtu"),
        ("NHRP-MIB", "nhrpCachePreference"),
        ("NHRP-MIB", "nhrpCacheStorageType"),
        ("NHRP-MIB", "nhrpCacheRowStatus"),
        ("NHRP-MIB", "nhrpPurgeCacheIdentifier"),
        ("NHRP-MIB", "nhrpPurgePrefixLength"),
        ("NHRP-MIB", "nhrpPurgeRequestID"),
        ("NHRP-MIB", "nhrpPurgeReplyExpected"),
        ("NHRP-MIB", "nhrpPurgeRowStatus"))
)
if mibBuilder.loadTexts:
    nhrpGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    nhrpGeneralGroup.setDescription("Objects that apply to both NHRP clients and NHRP servers.")

nhrpClientGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 71, 2, 2, 2)
)
nhrpClientGroup.setObjects(
      *(("NHRP-MIB", "nhrpClientInternetworkAddrType"),
        ("NHRP-MIB", "nhrpClientInternetworkAddr"),
        ("NHRP-MIB", "nhrpClientNbmaAddrType"),
        ("NHRP-MIB", "nhrpClientNbmaAddr"),
        ("NHRP-MIB", "nhrpClientNbmaSubaddr"),
        ("NHRP-MIB", "nhrpClientInitialRequestTimeout"),
        ("NHRP-MIB", "nhrpClientRegistrationRequestRetries"),
        ("NHRP-MIB", "nhrpClientResolutionRequestRetries"),
        ("NHRP-MIB", "nhrpClientPurgeRequestRetries"),
        ("NHRP-MIB", "nhrpClientDefaultMtu"),
        ("NHRP-MIB", "nhrpClientHoldTime"),
        ("NHRP-MIB", "nhrpClientRequestID"),
        ("NHRP-MIB", "nhrpClientStorageType"),
        ("NHRP-MIB", "nhrpClientRowStatus"),
        ("NHRP-MIB", "nhrpClientRegUniqueness"),
        ("NHRP-MIB", "nhrpClientRegState"),
        ("NHRP-MIB", "nhrpClientRegRowStatus"),
        ("NHRP-MIB", "nhrpClientNhsInternetworkAddrType"),
        ("NHRP-MIB", "nhrpClientNhsInternetworkAddr"),
        ("NHRP-MIB", "nhrpClientNhsNbmaAddrType"),
        ("NHRP-MIB", "nhrpClientNhsNbmaAddr"),
        ("NHRP-MIB", "nhrpClientNhsNbmaSubaddr"),
        ("NHRP-MIB", "nhrpClientNhsInUse"),
        ("NHRP-MIB", "nhrpClientNhsRowStatus"),
        ("NHRP-MIB", "nhrpClientStatTxResolveReq"),
        ("NHRP-MIB", "nhrpClientStatRxResolveReplyAck"),
        ("NHRP-MIB", "nhrpClientStatRxResolveReplyNakProhibited"),
        ("NHRP-MIB", "nhrpClientStatRxResolveReplyNakInsufResources"),
        ("NHRP-MIB", "nhrpClientStatRxResolveReplyNakNoBinding"),
        ("NHRP-MIB", "nhrpClientStatRxResolveReplyNakNotUnique"),
        ("NHRP-MIB", "nhrpClientStatTxRegisterReq"),
        ("NHRP-MIB", "nhrpClientStatRxRegisterAck"),
        ("NHRP-MIB", "nhrpClientStatRxRegisterNakProhibited"),
        ("NHRP-MIB", "nhrpClientStatRxRegisterNakInsufResources"),
        ("NHRP-MIB", "nhrpClientStatRxRegisterNakAlreadyReg"),
        ("NHRP-MIB", "nhrpClientStatRxPurgeReq"),
        ("NHRP-MIB", "nhrpClientStatTxPurgeReq"),
        ("NHRP-MIB", "nhrpClientStatRxPurgeReply"),
        ("NHRP-MIB", "nhrpClientStatTxPurgeReply"),
        ("NHRP-MIB", "nhrpClientStatTxErrorIndication"),
        ("NHRP-MIB", "nhrpClientStatRxErrUnrecognizedExtension"),
        ("NHRP-MIB", "nhrpClientStatRxErrLoopDetected"),
        ("NHRP-MIB", "nhrpClientStatRxErrProtoAddrUnreachable"),
        ("NHRP-MIB", "nhrpClientStatRxErrProtoError"),
        ("NHRP-MIB", "nhrpClientStatRxErrSduSizeExceeded"),
        ("NHRP-MIB", "nhrpClientStatRxErrInvalidExtension"),
        ("NHRP-MIB", "nhrpClientStatRxErrAuthenticationFailure"),
        ("NHRP-MIB", "nhrpClientStatRxErrHopCountExceeded"),
        ("NHRP-MIB", "nhrpClientStatDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    nhrpClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    nhrpClientGroup.setDescription("Objects that apply only to NHRP clients.")

nhrpServerGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 71, 2, 2, 3)
)
nhrpServerGroup.setObjects(
      *(("NHRP-MIB", "nhrpServerInternetworkAddrType"),
        ("NHRP-MIB", "nhrpServerInternetworkAddr"),
        ("NHRP-MIB", "nhrpServerNbmaAddrType"),
        ("NHRP-MIB", "nhrpServerNbmaAddr"),
        ("NHRP-MIB", "nhrpServerNbmaSubaddr"),
        ("NHRP-MIB", "nhrpServerStorageType"),
        ("NHRP-MIB", "nhrpServerRowStatus"),
        ("NHRP-MIB", "nhrpServerCacheAuthoritative"),
        ("NHRP-MIB", "nhrpServerCacheUniqueness"),
        ("NHRP-MIB", "nhrpServerNhcPrefixLength"),
        ("NHRP-MIB", "nhrpServerNhcInternetworkAddrType"),
        ("NHRP-MIB", "nhrpServerNhcInternetworkAddr"),
        ("NHRP-MIB", "nhrpServerNhcNbmaAddrType"),
        ("NHRP-MIB", "nhrpServerNhcNbmaAddr"),
        ("NHRP-MIB", "nhrpServerNhcNbmaSubaddr"),
        ("NHRP-MIB", "nhrpServerNhcInUse"),
        ("NHRP-MIB", "nhrpServerNhcRowStatus"),
        ("NHRP-MIB", "nhrpServerStatRxResolveReq"),
        ("NHRP-MIB", "nhrpServerStatTxResolveReplyAck"),
        ("NHRP-MIB", "nhrpServerStatTxResolveReplyNakProhibited"),
        ("NHRP-MIB", "nhrpServerStatTxResolveReplyNakInsufResources"),
        ("NHRP-MIB", "nhrpServerStatTxResolveReplyNakNoBinding"),
        ("NHRP-MIB", "nhrpServerStatTxResolveReplyNakNotUnique"),
        ("NHRP-MIB", "nhrpServerStatRxRegisterReq"),
        ("NHRP-MIB", "nhrpServerStatTxRegisterAck"),
        ("NHRP-MIB", "nhrpServerStatTxRegisterNakProhibited"),
        ("NHRP-MIB", "nhrpServerStatTxRegisterNakInsufResources"),
        ("NHRP-MIB", "nhrpServerStatTxRegisterNakAlreadyReg"),
        ("NHRP-MIB", "nhrpServerStatRxPurgeReq"),
        ("NHRP-MIB", "nhrpServerStatTxPurgeReq"),
        ("NHRP-MIB", "nhrpServerStatRxPurgeReply"),
        ("NHRP-MIB", "nhrpServerStatTxPurgeReply"),
        ("NHRP-MIB", "nhrpServerStatRxErrUnrecognizedExtension"),
        ("NHRP-MIB", "nhrpServerStatRxErrLoopDetected"),
        ("NHRP-MIB", "nhrpServerStatRxErrProtoAddrUnreachable"),
        ("NHRP-MIB", "nhrpServerStatRxErrProtoError"),
        ("NHRP-MIB", "nhrpServerStatRxErrSduSizeExceeded"),
        ("NHRP-MIB", "nhrpServerStatRxErrInvalidExtension"),
        ("NHRP-MIB", "nhrpServerStatRxErrInvalidResReplyReceived"),
        ("NHRP-MIB", "nhrpServerStatRxErrAuthenticationFailure"),
        ("NHRP-MIB", "nhrpServerStatRxErrHopCountExceeded"),
        ("NHRP-MIB", "nhrpServerStatTxErrUnrecognizedExtension"),
        ("NHRP-MIB", "nhrpServerStatTxErrLoopDetected"),
        ("NHRP-MIB", "nhrpServerStatTxErrProtoAddrUnreachable"),
        ("NHRP-MIB", "nhrpServerStatTxErrProtoError"),
        ("NHRP-MIB", "nhrpServerStatTxErrSduSizeExceeded"),
        ("NHRP-MIB", "nhrpServerStatTxErrInvalidExtension"),
        ("NHRP-MIB", "nhrpServerStatTxErrAuthenticationFailure"),
        ("NHRP-MIB", "nhrpServerStatTxErrHopCountExceeded"),
        ("NHRP-MIB", "nhrpServerStatFwResolveReq"),
        ("NHRP-MIB", "nhrpServerStatFwResolveReply"),
        ("NHRP-MIB", "nhrpServerStatFwRegisterReq"),
        ("NHRP-MIB", "nhrpServerStatFwRegisterReply"),
        ("NHRP-MIB", "nhrpServerStatFwPurgeReq"),
        ("NHRP-MIB", "nhrpServerStatFwPurgeReply"),
        ("NHRP-MIB", "nhrpServerStatFwErrorIndication"),
        ("NHRP-MIB", "nhrpServerStatDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    nhrpServerGroup.setStatus("current")
if mibBuilder.loadTexts:
    nhrpServerGroup.setDescription("Objects that apply only to NHRP servers.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

nhrpModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 71, 2, 1, 1)
)
nhrpModuleCompliance.setObjects(
      *(("NHRP-MIB", "nhrpGeneralGroup"),
        ("NHRP-MIB", "nhrpClientGroup"),
        ("NHRP-MIB", "nhrpServerGroup"))
)
if mibBuilder.loadTexts:
    nhrpModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    nhrpModuleCompliance.setDescription("The compliance statement for the NHRP MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "NHRP-MIB",
    **{"NhrpGenAddr": NhrpGenAddr,
       "nhrpMIB": nhrpMIB,
       "nhrpObjects": nhrpObjects,
       "nhrpGeneralObjects": nhrpGeneralObjects,
       "nhrpNextIndex": nhrpNextIndex,
       "nhrpCacheTable": nhrpCacheTable,
       "nhrpCacheEntry": nhrpCacheEntry,
       "nhrpCacheInternetworkAddrType": nhrpCacheInternetworkAddrType,
       "nhrpCacheInternetworkAddr": nhrpCacheInternetworkAddr,
       "nhrpCacheIndex": nhrpCacheIndex,
       "nhrpCachePrefixLength": nhrpCachePrefixLength,
       "nhrpCacheNextHopInternetworkAddr": nhrpCacheNextHopInternetworkAddr,
       "nhrpCacheNbmaAddrType": nhrpCacheNbmaAddrType,
       "nhrpCacheNbmaAddr": nhrpCacheNbmaAddr,
       "nhrpCacheNbmaSubaddr": nhrpCacheNbmaSubaddr,
       "nhrpCacheType": nhrpCacheType,
       "nhrpCacheState": nhrpCacheState,
       "nhrpCacheHoldingTimeValid": nhrpCacheHoldingTimeValid,
       "nhrpCacheHoldingTime": nhrpCacheHoldingTime,
       "nhrpCacheNegotiatedMtu": nhrpCacheNegotiatedMtu,
       "nhrpCachePreference": nhrpCachePreference,
       "nhrpCacheStorageType": nhrpCacheStorageType,
       "nhrpCacheRowStatus": nhrpCacheRowStatus,
       "nhrpPurgeReqTable": nhrpPurgeReqTable,
       "nhrpPurgeReqEntry": nhrpPurgeReqEntry,
       "nhrpPurgeIndex": nhrpPurgeIndex,
       "nhrpPurgeCacheIdentifier": nhrpPurgeCacheIdentifier,
       "nhrpPurgePrefixLength": nhrpPurgePrefixLength,
       "nhrpPurgeRequestID": nhrpPurgeRequestID,
       "nhrpPurgeReplyExpected": nhrpPurgeReplyExpected,
       "nhrpPurgeRowStatus": nhrpPurgeRowStatus,
       "nhrpClientObjects": nhrpClientObjects,
       "nhrpClientTable": nhrpClientTable,
       "nhrpClientEntry": nhrpClientEntry,
       "nhrpClientIndex": nhrpClientIndex,
       "nhrpClientInternetworkAddrType": nhrpClientInternetworkAddrType,
       "nhrpClientInternetworkAddr": nhrpClientInternetworkAddr,
       "nhrpClientNbmaAddrType": nhrpClientNbmaAddrType,
       "nhrpClientNbmaAddr": nhrpClientNbmaAddr,
       "nhrpClientNbmaSubaddr": nhrpClientNbmaSubaddr,
       "nhrpClientInitialRequestTimeout": nhrpClientInitialRequestTimeout,
       "nhrpClientRegistrationRequestRetries": nhrpClientRegistrationRequestRetries,
       "nhrpClientResolutionRequestRetries": nhrpClientResolutionRequestRetries,
       "nhrpClientPurgeRequestRetries": nhrpClientPurgeRequestRetries,
       "nhrpClientDefaultMtu": nhrpClientDefaultMtu,
       "nhrpClientHoldTime": nhrpClientHoldTime,
       "nhrpClientRequestID": nhrpClientRequestID,
       "nhrpClientStorageType": nhrpClientStorageType,
       "nhrpClientRowStatus": nhrpClientRowStatus,
       "nhrpClientRegistrationTable": nhrpClientRegistrationTable,
       "nhrpClientRegistrationEntry": nhrpClientRegistrationEntry,
       "nhrpClientRegIndex": nhrpClientRegIndex,
       "nhrpClientRegUniqueness": nhrpClientRegUniqueness,
       "nhrpClientRegState": nhrpClientRegState,
       "nhrpClientRegRowStatus": nhrpClientRegRowStatus,
       "nhrpClientNhsTable": nhrpClientNhsTable,
       "nhrpClientNhsEntry": nhrpClientNhsEntry,
       "nhrpClientNhsIndex": nhrpClientNhsIndex,
       "nhrpClientNhsInternetworkAddrType": nhrpClientNhsInternetworkAddrType,
       "nhrpClientNhsInternetworkAddr": nhrpClientNhsInternetworkAddr,
       "nhrpClientNhsNbmaAddrType": nhrpClientNhsNbmaAddrType,
       "nhrpClientNhsNbmaAddr": nhrpClientNhsNbmaAddr,
       "nhrpClientNhsNbmaSubaddr": nhrpClientNhsNbmaSubaddr,
       "nhrpClientNhsInUse": nhrpClientNhsInUse,
       "nhrpClientNhsRowStatus": nhrpClientNhsRowStatus,
       "nhrpClientStatTable": nhrpClientStatTable,
       "nhrpClientStatEntry": nhrpClientStatEntry,
       "nhrpClientStatTxResolveReq": nhrpClientStatTxResolveReq,
       "nhrpClientStatRxResolveReplyAck": nhrpClientStatRxResolveReplyAck,
       "nhrpClientStatRxResolveReplyNakProhibited": nhrpClientStatRxResolveReplyNakProhibited,
       "nhrpClientStatRxResolveReplyNakInsufResources": nhrpClientStatRxResolveReplyNakInsufResources,
       "nhrpClientStatRxResolveReplyNakNoBinding": nhrpClientStatRxResolveReplyNakNoBinding,
       "nhrpClientStatRxResolveReplyNakNotUnique": nhrpClientStatRxResolveReplyNakNotUnique,
       "nhrpClientStatTxRegisterReq": nhrpClientStatTxRegisterReq,
       "nhrpClientStatRxRegisterAck": nhrpClientStatRxRegisterAck,
       "nhrpClientStatRxRegisterNakProhibited": nhrpClientStatRxRegisterNakProhibited,
       "nhrpClientStatRxRegisterNakInsufResources": nhrpClientStatRxRegisterNakInsufResources,
       "nhrpClientStatRxRegisterNakAlreadyReg": nhrpClientStatRxRegisterNakAlreadyReg,
       "nhrpClientStatRxPurgeReq": nhrpClientStatRxPurgeReq,
       "nhrpClientStatTxPurgeReq": nhrpClientStatTxPurgeReq,
       "nhrpClientStatRxPurgeReply": nhrpClientStatRxPurgeReply,
       "nhrpClientStatTxPurgeReply": nhrpClientStatTxPurgeReply,
       "nhrpClientStatTxErrorIndication": nhrpClientStatTxErrorIndication,
       "nhrpClientStatRxErrUnrecognizedExtension": nhrpClientStatRxErrUnrecognizedExtension,
       "nhrpClientStatRxErrLoopDetected": nhrpClientStatRxErrLoopDetected,
       "nhrpClientStatRxErrProtoAddrUnreachable": nhrpClientStatRxErrProtoAddrUnreachable,
       "nhrpClientStatRxErrProtoError": nhrpClientStatRxErrProtoError,
       "nhrpClientStatRxErrSduSizeExceeded": nhrpClientStatRxErrSduSizeExceeded,
       "nhrpClientStatRxErrInvalidExtension": nhrpClientStatRxErrInvalidExtension,
       "nhrpClientStatRxErrAuthenticationFailure": nhrpClientStatRxErrAuthenticationFailure,
       "nhrpClientStatRxErrHopCountExceeded": nhrpClientStatRxErrHopCountExceeded,
       "nhrpClientStatDiscontinuityTime": nhrpClientStatDiscontinuityTime,
       "nhrpServerObjects": nhrpServerObjects,
       "nhrpServerTable": nhrpServerTable,
       "nhrpServerEntry": nhrpServerEntry,
       "nhrpServerIndex": nhrpServerIndex,
       "nhrpServerInternetworkAddrType": nhrpServerInternetworkAddrType,
       "nhrpServerInternetworkAddr": nhrpServerInternetworkAddr,
       "nhrpServerNbmaAddrType": nhrpServerNbmaAddrType,
       "nhrpServerNbmaAddr": nhrpServerNbmaAddr,
       "nhrpServerNbmaSubaddr": nhrpServerNbmaSubaddr,
       "nhrpServerStorageType": nhrpServerStorageType,
       "nhrpServerRowStatus": nhrpServerRowStatus,
       "nhrpServerCacheTable": nhrpServerCacheTable,
       "nhrpServerCacheEntry": nhrpServerCacheEntry,
       "nhrpServerCacheAuthoritative": nhrpServerCacheAuthoritative,
       "nhrpServerCacheUniqueness": nhrpServerCacheUniqueness,
       "nhrpServerNhcTable": nhrpServerNhcTable,
       "nhrpServerNhcEntry": nhrpServerNhcEntry,
       "nhrpServerNhcIndex": nhrpServerNhcIndex,
       "nhrpServerNhcPrefixLength": nhrpServerNhcPrefixLength,
       "nhrpServerNhcInternetworkAddrType": nhrpServerNhcInternetworkAddrType,
       "nhrpServerNhcInternetworkAddr": nhrpServerNhcInternetworkAddr,
       "nhrpServerNhcNbmaAddrType": nhrpServerNhcNbmaAddrType,
       "nhrpServerNhcNbmaAddr": nhrpServerNhcNbmaAddr,
       "nhrpServerNhcNbmaSubaddr": nhrpServerNhcNbmaSubaddr,
       "nhrpServerNhcInUse": nhrpServerNhcInUse,
       "nhrpServerNhcRowStatus": nhrpServerNhcRowStatus,
       "nhrpServerStatTable": nhrpServerStatTable,
       "nhrpServerStatEntry": nhrpServerStatEntry,
       "nhrpServerStatRxResolveReq": nhrpServerStatRxResolveReq,
       "nhrpServerStatTxResolveReplyAck": nhrpServerStatTxResolveReplyAck,
       "nhrpServerStatTxResolveReplyNakProhibited": nhrpServerStatTxResolveReplyNakProhibited,
       "nhrpServerStatTxResolveReplyNakInsufResources": nhrpServerStatTxResolveReplyNakInsufResources,
       "nhrpServerStatTxResolveReplyNakNoBinding": nhrpServerStatTxResolveReplyNakNoBinding,
       "nhrpServerStatTxResolveReplyNakNotUnique": nhrpServerStatTxResolveReplyNakNotUnique,
       "nhrpServerStatRxRegisterReq": nhrpServerStatRxRegisterReq,
       "nhrpServerStatTxRegisterAck": nhrpServerStatTxRegisterAck,
       "nhrpServerStatTxRegisterNakProhibited": nhrpServerStatTxRegisterNakProhibited,
       "nhrpServerStatTxRegisterNakInsufResources": nhrpServerStatTxRegisterNakInsufResources,
       "nhrpServerStatTxRegisterNakAlreadyReg": nhrpServerStatTxRegisterNakAlreadyReg,
       "nhrpServerStatRxPurgeReq": nhrpServerStatRxPurgeReq,
       "nhrpServerStatTxPurgeReq": nhrpServerStatTxPurgeReq,
       "nhrpServerStatRxPurgeReply": nhrpServerStatRxPurgeReply,
       "nhrpServerStatTxPurgeReply": nhrpServerStatTxPurgeReply,
       "nhrpServerStatRxErrUnrecognizedExtension": nhrpServerStatRxErrUnrecognizedExtension,
       "nhrpServerStatRxErrLoopDetected": nhrpServerStatRxErrLoopDetected,
       "nhrpServerStatRxErrProtoAddrUnreachable": nhrpServerStatRxErrProtoAddrUnreachable,
       "nhrpServerStatRxErrProtoError": nhrpServerStatRxErrProtoError,
       "nhrpServerStatRxErrSduSizeExceeded": nhrpServerStatRxErrSduSizeExceeded,
       "nhrpServerStatRxErrInvalidExtension": nhrpServerStatRxErrInvalidExtension,
       "nhrpServerStatRxErrInvalidResReplyReceived": nhrpServerStatRxErrInvalidResReplyReceived,
       "nhrpServerStatRxErrAuthenticationFailure": nhrpServerStatRxErrAuthenticationFailure,
       "nhrpServerStatRxErrHopCountExceeded": nhrpServerStatRxErrHopCountExceeded,
       "nhrpServerStatTxErrUnrecognizedExtension": nhrpServerStatTxErrUnrecognizedExtension,
       "nhrpServerStatTxErrLoopDetected": nhrpServerStatTxErrLoopDetected,
       "nhrpServerStatTxErrProtoAddrUnreachable": nhrpServerStatTxErrProtoAddrUnreachable,
       "nhrpServerStatTxErrProtoError": nhrpServerStatTxErrProtoError,
       "nhrpServerStatTxErrSduSizeExceeded": nhrpServerStatTxErrSduSizeExceeded,
       "nhrpServerStatTxErrInvalidExtension": nhrpServerStatTxErrInvalidExtension,
       "nhrpServerStatTxErrAuthenticationFailure": nhrpServerStatTxErrAuthenticationFailure,
       "nhrpServerStatTxErrHopCountExceeded": nhrpServerStatTxErrHopCountExceeded,
       "nhrpServerStatFwResolveReq": nhrpServerStatFwResolveReq,
       "nhrpServerStatFwResolveReply": nhrpServerStatFwResolveReply,
       "nhrpServerStatFwRegisterReq": nhrpServerStatFwRegisterReq,
       "nhrpServerStatFwRegisterReply": nhrpServerStatFwRegisterReply,
       "nhrpServerStatFwPurgeReq": nhrpServerStatFwPurgeReq,
       "nhrpServerStatFwPurgeReply": nhrpServerStatFwPurgeReply,
       "nhrpServerStatFwErrorIndication": nhrpServerStatFwErrorIndication,
       "nhrpServerStatDiscontinuityTime": nhrpServerStatDiscontinuityTime,
       "nhrpConformance": nhrpConformance,
       "nhrpCompliances": nhrpCompliances,
       "nhrpModuleCompliance": nhrpModuleCompliance,
       "nhrpGroups": nhrpGroups,
       "nhrpGeneralGroup": nhrpGeneralGroup,
       "nhrpClientGroup": nhrpClientGroup,
       "nhrpServerGroup": nhrpServerGroup}
)
