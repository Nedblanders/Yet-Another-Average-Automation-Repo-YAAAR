# SNMP MIB module (CISCO-NAT-CGN-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NAT-CGN-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:42 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(NatBehaviorType,
 NatPoolingType,
 natCountersEntry,
 natInstanceEntry,
 natInstanceIndex) = mibBuilder.importSymbols(
    "NAT-MIB",
    "NatBehaviorType",
    "NatPoolingType",
    "natCountersEntry",
    "natInstanceEntry",
    "natInstanceIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoNatCgnExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818)
)
if mibBuilder.loadTexts:
    ciscoNatCgnExtMIB.setRevisions(
        ("2014-04-03 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNatCgnExtMIB.setLastUpdated("201404030000Z")
if mibBuilder.loadTexts:
    ciscoNatCgnExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNatCgnExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNatCgnExtMIB.setDescription("This MIB module extends the IETF draft NAT MIB available at http://tools.ietf.org/html/draft-ietf-behave-nat-mib-11 The extensions are intended to address the needs of the Carrier Grade NAT (CGN), also known as Large Scale NAT (LSN). GLOSSARY ========== Address mapping - is used to refer to association between a private IP to public IP (in case of NAT44 and DS Lite) or source IPv6 address to IPv4 address in case of NAT64 stateful application. Mapping - A mapping used to refer to a NAT translation record. It is a record held in memory that maps a private IP address and port to a public IP address and port. Subscriber - A subscriber is a record held in memory that provides IP address and other details of an end user device which has one or more mappings. Session - A session is a record maintained in memory that identifies a flow. The flow is uniquely identified by the source IPv4/IPv6 address, source port, translated IP address, translated source port, destination IPv4/IPv6 address and destination port. In to Out packet - A packet originating from a subscriber, with a private source address (or with an IPv6 address in case of NAT64), destined to a host with a public IP address. This packet needs NAT (or NAPT) service. Out to In packet - A packet originating from a host on the public Internet (or any host with a routable/public) source address, whose destination address is a mapped (translated) IP address. This packet needs reverse-NAT. Bulk port allocation - A NAT instance can be configured pre-allocate a range of contiguous ports instead of a single port. A mapping log record is created indicating the range of ports allocated to this subscriber. This is done in anticipation that the subscriber is likely to send packets that require more mappings to be created. For the subsequent mapping requests, one of the pre-allocated port is used and no additional log entries need to be created. This is a technique used to reduce the volume of translation record data.")


# Types definitions


# TEXTUAL-CONVENTIONS



class NatCgnInstanceType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("nat44", 1),
          ("nat64Stateful", 2),
          ("dsLite", 3))
    )

    if mibBuilder.loadTexts:
        description = "A value that represents a type of NAT instance. nat44(1): This is the traditional Network Address Translation from IPv4 to IPv4, explained in RFC 4787. nat64Stateful(2): This is the IPv6 to IPv4 translation (that is, Address Family translation), explained in RFC 6146. dsLite(3): This is the Dual Stack Lite, explained in RFC 6333."


class NatCgnALGType(TextualConvention, Integer32):
    status = "current"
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
        *(("algActiveFTP", 1),
          ("algDNS", 2),
          ("algH323", 3),
          ("algHTTP", 4),
          ("algLDAP", 5),
          ("algMSRPC", 6),
          ("algNetBIOS", 7),
          ("algPCP", 8),
          ("algPPTP", 9),
          ("algRCMD", 10),
          ("algRTSP", 11),
          ("algSCCP", 12),
          ("algSIP", 13),
          ("algSunRPC", 14))
    )

    if mibBuilder.loadTexts:
        description = "A value that represents ALG (Application Level Gateway) protocol type."


# MIB Managed Objects in the order of their OIDs

_CiscoNatCgnExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNatCgnExtMIBNotifs = _CiscoNatCgnExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 0)
)
_CiscoNatCgnExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNatCgnExtMIBObjects = _CiscoNatCgnExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1)
)
_CNatCgnInstanceTable_Object = MibTable
cNatCgnInstanceTable = _CNatCgnInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1)
)
if mibBuilder.loadTexts:
    cNatCgnInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceTable.setDescription("This table lists the NAT instances configured on the device.")
_CNatCgnInstanceEntry_Object = MibTableRow
cNatCgnInstanceEntry = _CNatCgnInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cNatCgnInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceEntry.setDescription("An entry describes a NAT instance configured on the device. The parameters include the type of the NAT instance and the important configuration elements.")
_CNatCgnInstanceType_Type = NatCgnInstanceType
_CNatCgnInstanceType_Object = MibTableColumn
cNatCgnInstanceType = _CNatCgnInstanceType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 1),
    _CNatCgnInstanceType_Type()
)
cNatCgnInstanceType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceType.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceType.setDescription("This object specifies the type of the NAT instance. If the instance type is changed, the service-type attribute of the corresponding interfaces will also need to be changed.")


class _CNatCgnInstanceServiceName_Type(SnmpAdminString):
    """Custom type cNatCgnInstanceServiceName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CNatCgnInstanceServiceName_Type.__name__ = "SnmpAdminString"
_CNatCgnInstanceServiceName_Object = MibTableColumn
cNatCgnInstanceServiceName = _CNatCgnInstanceServiceName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 2),
    _CNatCgnInstanceServiceName_Type()
)
cNatCgnInstanceServiceName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceServiceName.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceServiceName.setDescription("This object specifies the CGN service name of this instance.")


class _CNatCgnInstanceVrf_Type(SnmpAdminString):
    """Custom type cNatCgnInstanceVrf based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CNatCgnInstanceVrf_Type.__name__ = "SnmpAdminString"
_CNatCgnInstanceVrf_Object = MibTableColumn
cNatCgnInstanceVrf = _CNatCgnInstanceVrf_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 3),
    _CNatCgnInstanceVrf_Type()
)
cNatCgnInstanceVrf.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceVrf.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceVrf.setDescription("This object specifies the name the VRF that is bringing in subscriber's traffic that needs to undergo NAT.")


class _CNatCgnInstanceInterface_Type(SnmpAdminString):
    """Custom type cNatCgnInstanceInterface based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CNatCgnInstanceInterface_Type.__name__ = "SnmpAdminString"
_CNatCgnInstanceInterface_Object = MibTableColumn
cNatCgnInstanceInterface = _CNatCgnInstanceInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 4),
    _CNatCgnInstanceInterface_Type()
)
cNatCgnInstanceInterface.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceInterface.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceInterface.setDescription("This object specifies the name the interface that is bringing in subscriber's traffic that needs to undergo NAT. Typically either the cNatCgnInstanceVrf or cNatCgnInstanceInterface is needed to be configured, but not both.")
_CNatCgnInstanceBehaviorType_Type = NatBehaviorType
_CNatCgnInstanceBehaviorType_Object = MibTableColumn
cNatCgnInstanceBehaviorType = _CNatCgnInstanceBehaviorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 5),
    _CNatCgnInstanceBehaviorType_Type()
)
cNatCgnInstanceBehaviorType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceBehaviorType.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceBehaviorType.setDescription("This object specifies the configured NAT mapping behavior for this instance.")
_CNatCgnInstancePoolingType_Type = NatPoolingType
_CNatCgnInstancePoolingType_Object = MibTableColumn
cNatCgnInstancePoolingType = _CNatCgnInstancePoolingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 6),
    _CNatCgnInstancePoolingType_Type()
)
cNatCgnInstancePoolingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstancePoolingType.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstancePoolingType.setDescription("This object specifies the configured NAT address pooling type for this instance.")


class _CNatCgnInstanceProtocolPortLimit_Type(Unsigned32):
    """Custom type cNatCgnInstanceProtocolPortLimit based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CNatCgnInstanceProtocolPortLimit_Type.__name__ = "Unsigned32"
_CNatCgnInstanceProtocolPortLimit_Object = MibTableColumn
cNatCgnInstanceProtocolPortLimit = _CNatCgnInstanceProtocolPortLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 7),
    _CNatCgnInstanceProtocolPortLimit_Type()
)
cNatCgnInstanceProtocolPortLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceProtocolPortLimit.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceProtocolPortLimit.setDescription("This object specifies the configured protocol port limit. This is the maximum number of active mappings each subscriber can have at any given time. Value of zero means, it is unlimited.")


class _CNatCgnInstanceProtocolPortBulkAllocControl_Type(Unsigned32):
    """Custom type cNatCgnInstanceProtocolPortBulkAllocControl based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CNatCgnInstanceProtocolPortBulkAllocControl_Type.__name__ = "Unsigned32"
_CNatCgnInstanceProtocolPortBulkAllocControl_Object = MibTableColumn
cNatCgnInstanceProtocolPortBulkAllocControl = _CNatCgnInstanceProtocolPortBulkAllocControl_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 1, 1, 8),
    _CNatCgnInstanceProtocolPortBulkAllocControl_Type()
)
cNatCgnInstanceProtocolPortBulkAllocControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnInstanceProtocolPortBulkAllocControl.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnInstanceProtocolPortBulkAllocControl.setDescription("This object specifies the configured bulk port allocation size. Value of 0 means, bulk allocation is not applicable (or not supported). Value of 1 means, it is not enabled, that is, ports are allocated individually and not in bulk.")
_CNatCgnCounters_ObjectIdentity = ObjectIdentity
cNatCgnCounters = _CNatCgnCounters_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2)
)
_CNatCgnCounterTable_Object = MibTable
cNatCgnCounterTable = _CNatCgnCounterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cNatCgnCounterTable.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterTable.setDescription("This table lists the counters of NAT instances in the device.")
_CNatCgnCounterEntry_Object = MibTableRow
cNatCgnCounterEntry = _CNatCgnCounterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1)
)
if mibBuilder.loadTexts:
    cNatCgnCounterEntry.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterEntry.setDescription("An entry contains the additional statistics of a NAT instance.")
_CNatCgnCounterSessionCreations_Type = Counter64
_CNatCgnCounterSessionCreations_Object = MibTableColumn
cNatCgnCounterSessionCreations = _CNatCgnCounterSessionCreations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 1),
    _CNatCgnCounterSessionCreations_Type()
)
cNatCgnCounterSessionCreations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionCreations.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionCreations.setDescription("This object indicates the number of sessions created since the instance is up.")
_CNatCgnCounterSessionRemovals_Type = Counter64
_CNatCgnCounterSessionRemovals_Object = MibTableColumn
cNatCgnCounterSessionRemovals = _CNatCgnCounterSessionRemovals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 2),
    _CNatCgnCounterSessionRemovals_Type()
)
cNatCgnCounterSessionRemovals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionRemovals.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionRemovals.setDescription("This object indicates the number of sessions removed since the instance is up. The number of active sessions is equal to cNatCgnCounterSessionCreations - cNatCgnCounterSessionRemovals.")
_CNatCgnCounterOutOfSessionDrops_Type = Counter64
_CNatCgnCounterOutOfSessionDrops_Object = MibTableColumn
cNatCgnCounterOutOfSessionDrops = _CNatCgnCounterOutOfSessionDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 3),
    _CNatCgnCounterOutOfSessionDrops_Type()
)
cNatCgnCounterOutOfSessionDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterOutOfSessionDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterOutOfSessionDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterOutOfSessionDrops.setDescription("This object indicates the number of packets dropped because they required a new session entry to be created, however, there is no space to create new sessions.")
_CNatCgnCounterSessionLimitDrops_Type = Counter64
_CNatCgnCounterSessionLimitDrops_Object = MibTableColumn
cNatCgnCounterSessionLimitDrops = _CNatCgnCounterSessionLimitDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 4),
    _CNatCgnCounterSessionLimitDrops_Type()
)
cNatCgnCounterSessionLimitDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionLimitDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionLimitDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterSessionLimitDrops.setDescription("This object indicates the number of packets in either in to out or out to in direction dropped because of exceeding limit on session entries.")
_CNatCgnCounterNoMappingEntryDrops_Type = Counter64
_CNatCgnCounterNoMappingEntryDrops_Object = MibTableColumn
cNatCgnCounterNoMappingEntryDrops = _CNatCgnCounterNoMappingEntryDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 5),
    _CNatCgnCounterNoMappingEntryDrops_Type()
)
cNatCgnCounterNoMappingEntryDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterNoMappingEntryDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterNoMappingEntryDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterNoMappingEntryDrops.setDescription("This object indicates the number of packets in the out to in direction not translated because there was no mapping found.")
_CNatCgnCounterSourceIPOutOfRangeDrops_Type = Counter64
_CNatCgnCounterSourceIPOutOfRangeDrops_Object = MibTableColumn
cNatCgnCounterSourceIPOutOfRangeDrops = _CNatCgnCounterSourceIPOutOfRangeDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 6),
    _CNatCgnCounterSourceIPOutOfRangeDrops_Type()
)
cNatCgnCounterSourceIPOutOfRangeDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterSourceIPOutOfRangeDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterSourceIPOutOfRangeDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterSourceIPOutOfRangeDrops.setDescription("This object indicates the number of packets in the in to out direction not translated because source address was out of configured prefix or range. For NAT44 configured in predefined mode, NAT64 stateful or DS Lite, it could be drops due to source IP address not matching the configured prefix bits.")
_CNatCgnCounterEndPointFilteringDrops_Type = Counter64
_CNatCgnCounterEndPointFilteringDrops_Object = MibTableColumn
cNatCgnCounterEndPointFilteringDrops = _CNatCgnCounterEndPointFilteringDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 7),
    _CNatCgnCounterEndPointFilteringDrops_Type()
)
cNatCgnCounterEndPointFilteringDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterEndPointFilteringDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterEndPointFilteringDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterEndPointFilteringDrops.setDescription("This object indicates the number of packets in the out to in direction dropped because of end point dependent filtering policy. Note, the value of this object should be interpreted in conjunction with the value of cNatCgnInstanceBehaviorType. If the NAT instance is configured with endpointIndependent behavior, the instance is not supposed to filter or drop any packets based on the destination. In such case this counter could either be zero or could be the number of packets passed which would have otherwise be filtered and dropped if cNatCgnInstanceBehaviorType is set to addressDependent or addressAndPortDependent.")
_CNatCgnCounterTCPSequenceDrops_Type = Counter64
_CNatCgnCounterTCPSequenceDrops_Object = MibTableColumn
cNatCgnCounterTCPSequenceDrops = _CNatCgnCounterTCPSequenceDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 8),
    _CNatCgnCounterTCPSequenceDrops_Type()
)
cNatCgnCounterTCPSequenceDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterTCPSequenceDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterTCPSequenceDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterTCPSequenceDrops.setDescription("This object indicates the number of packets in the out to in direction dropped because TCP sequence check failed.")
_CNatCgnCounterTCPMappingDrops_Type = Counter64
_CNatCgnCounterTCPMappingDrops_Object = MibTableColumn
cNatCgnCounterTCPMappingDrops = _CNatCgnCounterTCPMappingDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 9),
    _CNatCgnCounterTCPMappingDrops_Type()
)
cNatCgnCounterTCPMappingDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterTCPMappingDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterTCPMappingDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterTCPMappingDrops.setDescription("This object indicates the number of TCP packets in the in to out direction dropped because a new mapping was required to be created, however TCP SYN flag was not set.")
_CNatCgnCounterFragmentPktsInToOutDrops_Type = Counter64
_CNatCgnCounterFragmentPktsInToOutDrops_Object = MibTableColumn
cNatCgnCounterFragmentPktsInToOutDrops = _CNatCgnCounterFragmentPktsInToOutDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 10),
    _CNatCgnCounterFragmentPktsInToOutDrops_Type()
)
cNatCgnCounterFragmentPktsInToOutDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterFragmentPktsInToOutDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterFragmentPktsInToOutDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterFragmentPktsInToOutDrops.setDescription("This object indicates the number of fragmented packets in the in to out direction dropped due to errors such as timed out waiting for first fragment or no space to hold the fragment.")
_CNatCgnCounterFragmentPktsOutToInDrops_Type = Counter64
_CNatCgnCounterFragmentPktsOutToInDrops_Object = MibTableColumn
cNatCgnCounterFragmentPktsOutToInDrops = _CNatCgnCounterFragmentPktsOutToInDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 11),
    _CNatCgnCounterFragmentPktsOutToInDrops_Type()
)
cNatCgnCounterFragmentPktsOutToInDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterFragmentPktsOutToInDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterFragmentPktsOutToInDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cNatCgnCounterFragmentPktsOutToInDrops.setDescription("This object indicates the number of fragmented packets in the out to in direction dropped due to errors such as timed out waiting for first fragment or no space to hold the fragment.")


class _CNatCgnCounterCurrentPortAllocation_Type(Integer32):
    """Custom type cNatCgnCounterCurrentPortAllocation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CNatCgnCounterCurrentPortAllocation_Type.__name__ = "Integer32"
_CNatCgnCounterCurrentPortAllocation_Object = MibTableColumn
cNatCgnCounterCurrentPortAllocation = _CNatCgnCounterCurrentPortAllocation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 12),
    _CNatCgnCounterCurrentPortAllocation_Type()
)
cNatCgnCounterCurrentPortAllocation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterCurrentPortAllocation.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterCurrentPortAllocation.setDescription("This object indicates the current average port allocation across all available public IP addresses applied to this NAT instance. When bulk allocation is enabled (that is, the value of cNatCgnInstanceProtocolPortBulkAllocControl is more than 1), this value will include all the ports pre-allocated in bulk (whether they are in use or not).")


class _CNatCgnCounterPortUsageLowThreshold_Type(Integer32):
    """Custom type cNatCgnCounterPortUsageLowThreshold based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CNatCgnCounterPortUsageLowThreshold_Type.__name__ = "Integer32"
_CNatCgnCounterPortUsageLowThreshold_Object = MibTableColumn
cNatCgnCounterPortUsageLowThreshold = _CNatCgnCounterPortUsageLowThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 13),
    _CNatCgnCounterPortUsageLowThreshold_Type()
)
cNatCgnCounterPortUsageLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageLowThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageLowThreshold.setDescription("This object specifies the low threshold in percentage of available public ports that are used up. The notification cNatCgnNotifPortUsageWatermarkLow is sent once the value of cNatCgnCounterAveragePortAllocation becomes less than or equal to this value. If this object is set to zero, the notification is not generated.")


class _CNatCgnCounterPortUsageClearLowThreshold_Type(Integer32):
    """Custom type cNatCgnCounterPortUsageClearLowThreshold based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CNatCgnCounterPortUsageClearLowThreshold_Type.__name__ = "Integer32"
_CNatCgnCounterPortUsageClearLowThreshold_Object = MibTableColumn
cNatCgnCounterPortUsageClearLowThreshold = _CNatCgnCounterPortUsageClearLowThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 14),
    _CNatCgnCounterPortUsageClearLowThreshold_Type()
)
cNatCgnCounterPortUsageClearLowThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageClearLowThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageClearLowThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageClearLowThreshold.setDescription("This object specifies the clear low threshold in percentage of available public ports that are used up. The notification cNatCgnNotifPortUsageWatermarkLowClear is sent once the value of cNatCgnCounterAveragePortAllocation becomes more than or equal to this value. If this object is set to zero, the notification is not generated. Implementations must ensure that values of objects cNatCgnCounterPortUsageClearLowThreshold and cNatCgnCounterPortUsageLowThreshold remain consistent. For example, an implementation must respond with an inconsistentValue error if an attempt is made to set the the value of cNatCgnCounterPortUsageClearLowThreshold to be less than or equal to that of cNatCgnCounterPortUsageLowThreshold and vice versa.")


class _CNatCgnCounterPortUsageHighThreshold_Type(Integer32):
    """Custom type cNatCgnCounterPortUsageHighThreshold based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CNatCgnCounterPortUsageHighThreshold_Type.__name__ = "Integer32"
_CNatCgnCounterPortUsageHighThreshold_Object = MibTableColumn
cNatCgnCounterPortUsageHighThreshold = _CNatCgnCounterPortUsageHighThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 15),
    _CNatCgnCounterPortUsageHighThreshold_Type()
)
cNatCgnCounterPortUsageHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageHighThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageHighThreshold.setDescription("This object specifies the high threshold in percentage of available public ports that are used up. The notification cNatCgnNotifPortUsageWatermarkHigh is sent once the value of cNatCgnCounterAveragePortAllocation becomes higher than or equal to this value. If this field is set to zero, the notification is not generated.")


class _CNatCgnCounterPortUsageClearHighThreshold_Type(Integer32):
    """Custom type cNatCgnCounterPortUsageClearHighThreshold based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CNatCgnCounterPortUsageClearHighThreshold_Type.__name__ = "Integer32"
_CNatCgnCounterPortUsageClearHighThreshold_Object = MibTableColumn
cNatCgnCounterPortUsageClearHighThreshold = _CNatCgnCounterPortUsageClearHighThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 16),
    _CNatCgnCounterPortUsageClearHighThreshold_Type()
)
cNatCgnCounterPortUsageClearHighThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageClearHighThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageClearHighThreshold.setUnits("percent")
if mibBuilder.loadTexts:
    cNatCgnCounterPortUsageClearHighThreshold.setDescription("This object specifies the clear high threshold in percentage of available public ports that are used up. The notification cNatCgnNotifPortUsageWatermarkHighClear is sent once the value of cNatCgnCounterAveragePortAllocation becomes less than or equal to this value. If this object is set to zero, the notification is not generated. Implementations must ensure that values of objects cNatCgnCounterPortUsageClearHighThreshold and cNatCgnCounterPortUsageHighThreshold remain consistent. For example, an implementation must respond with an inconsistentValue error if an attempt is made to set the the value of cNatCgnCounterPortUsageClearHighThreshold to be more than or equal to that of cNatCgnCounterPortUsageHighThreshold and vice versa.")


class _CNatCgnCounterAverageBulkPortUsage_Type(Gauge32):
    """Custom type cNatCgnCounterAverageBulkPortUsage based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CNatCgnCounterAverageBulkPortUsage_Type.__name__ = "Gauge32"
_CNatCgnCounterAverageBulkPortUsage_Object = MibTableColumn
cNatCgnCounterAverageBulkPortUsage = _CNatCgnCounterAverageBulkPortUsage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 1, 1, 17),
    _CNatCgnCounterAverageBulkPortUsage_Type()
)
cNatCgnCounterAverageBulkPortUsage.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnCounterAverageBulkPortUsage.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCounterAverageBulkPortUsage.setDescription("This object indicates the average percentage usage of ports pre-allocated in bulk. This value is valid only if the bulk allocation is configured. That is the value specified by the cNatCgnInstanceProtocolPortBulkAllocControl is more than 1. This value gives hints about effectiveness of bulk port allocation technique. A very low percentage of bulk port usage may suggest that, bulk allocation size be reduced. On the other hand, a value close to 100 may hint at increasing the bulk size to further reduce log data volume.")
_CNatCgnLogStatTable_Object = MibTable
cNatCgnLogStatTable = _CNatCgnLogStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cNatCgnLogStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatTable.setDescription("This table lists the logging statistics of each NAT instance in the device.")
_CNatCgnLogStatEntry_Object = MibTableRow
cNatCgnLogStatEntry = _CNatCgnLogStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1)
)
cNatCgnLogStatEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
)
if mibBuilder.loadTexts:
    cNatCgnLogStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatEntry.setDescription("An entry describes the logging related statistics of a NAT instance.")
_CNatCgnLogStatMappingCreateRecords_Type = Counter64
_CNatCgnLogStatMappingCreateRecords_Object = MibTableColumn
cNatCgnLogStatMappingCreateRecords = _CNatCgnLogStatMappingCreateRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 1),
    _CNatCgnLogStatMappingCreateRecords_Type()
)
cNatCgnLogStatMappingCreateRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatMappingCreateRecords.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatMappingCreateRecords.setDescription("This object indicates the number of translation create records generated. It could be Netflow or Syslog records. It may not always necessarily be equal to number of mappings created (natMappingCreations of the NAT-MIB). If bulk allocation is enabled, this number could be much smaller than natMappingCreations. If the NAT mode is configured to be pre-defined or if logging is not configured, this could be zero.")
_CNatCgnLogStatMappingDeleteRecords_Type = Counter64
_CNatCgnLogStatMappingDeleteRecords_Object = MibTableColumn
cNatCgnLogStatMappingDeleteRecords = _CNatCgnLogStatMappingDeleteRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 2),
    _CNatCgnLogStatMappingDeleteRecords_Type()
)
cNatCgnLogStatMappingDeleteRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatMappingDeleteRecords.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatMappingDeleteRecords.setDescription("This object indicates the number of translation delete records generated. It could be Netflow or Syslog records. It may not always necessarily be equal to number of mappings deleted (natMappingRemovals of the NAT-MIB). If bulk allocation is enabled, this number could be much smaller than natMappingRemovals. If the NAT mode is configured to be pre-defined or if logging is not configured, this could be zero.")
_CNatCgnLogStatSessionCreateRecords_Type = Counter64
_CNatCgnLogStatSessionCreateRecords_Object = MibTableColumn
cNatCgnLogStatSessionCreateRecords = _CNatCgnLogStatSessionCreateRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 3),
    _CNatCgnLogStatSessionCreateRecords_Type()
)
cNatCgnLogStatSessionCreateRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatSessionCreateRecords.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatSessionCreateRecords.setDescription("This object indicates the number of session create records generated. It could be Netflow or Syslog records. It may not always necessarily be equal to number of sessions created (cNatCgnCounterSessionCreations). If logging is not configured or if session logging is not configured, this could be zero.")
_CNatCgnLogStatSessionDeleteRecords_Type = Counter64
_CNatCgnLogStatSessionDeleteRecords_Object = MibTableColumn
cNatCgnLogStatSessionDeleteRecords = _CNatCgnLogStatSessionDeleteRecords_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 4),
    _CNatCgnLogStatSessionDeleteRecords_Type()
)
cNatCgnLogStatSessionDeleteRecords.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatSessionDeleteRecords.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatSessionDeleteRecords.setDescription("This object indicates the number of session delete records generated. It could be Netflow or Syslog records. It may not always necessarily be equal to number of sessions deleted (cNatCgnCounterSessionRemovals). If the logging is not configured or if session logging is not configured, this could be zero.")
_CNatCgnLogStatNetflowPackets_Type = Counter64
_CNatCgnLogStatNetflowPackets_Object = MibTableColumn
cNatCgnLogStatNetflowPackets = _CNatCgnLogStatNetflowPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 5),
    _CNatCgnLogStatNetflowPackets_Type()
)
cNatCgnLogStatNetflowPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatNetflowPackets.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatNetflowPackets.setDescription("This object indicates the number of Netflow packets generated. This includes the packet which could not be sent out due to congestion or other reasons.")
_CNatCgnLogStatNetflowPacketDrops_Type = Counter64
_CNatCgnLogStatNetflowPacketDrops_Object = MibTableColumn
cNatCgnLogStatNetflowPacketDrops = _CNatCgnLogStatNetflowPacketDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 6),
    _CNatCgnLogStatNetflowPacketDrops_Type()
)
cNatCgnLogStatNetflowPacketDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatNetflowPacketDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatNetflowPacketDrops.setDescription("This object indicates the number of Netflow packets which could not be sent out due to congestion or other errors within the CGN device. This does not include any drops along the way to the collector.")
_CNatCgnLogStatSyslogPackets_Type = Counter64
_CNatCgnLogStatSyslogPackets_Object = MibTableColumn
cNatCgnLogStatSyslogPackets = _CNatCgnLogStatSyslogPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 7),
    _CNatCgnLogStatSyslogPackets_Type()
)
cNatCgnLogStatSyslogPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatSyslogPackets.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatSyslogPackets.setDescription("This object indicates the number of Syslog packets generated. This includes the packet which could not be sent out due to congestion or other reasons.")
_CNatCgnLogStatSyslogPacketDrops_Type = Counter64
_CNatCgnLogStatSyslogPacketDrops_Object = MibTableColumn
cNatCgnLogStatSyslogPacketDrops = _CNatCgnLogStatSyslogPacketDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 2, 1, 8),
    _CNatCgnLogStatSyslogPacketDrops_Type()
)
cNatCgnLogStatSyslogPacketDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnLogStatSyslogPacketDrops.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnLogStatSyslogPacketDrops.setDescription("This object indicates the number of Syslog packets which could not be sent out due to congestion or other errors within the CGN device. This does not include any drops along the way to the collector.")
_CNatCgnALGCountersTable_Object = MibTable
cNatCgnALGCountersTable = _CNatCgnALGCountersTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cNatCgnALGCountersTable.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGCountersTable.setDescription("This table lists the application level gateway status and counters for each ALG type and for each NAT instance in the device.")
_CNatCgnALGCountersEntry_Object = MibTableRow
cNatCgnALGCountersEntry = _CNatCgnALGCountersEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1)
)
cNatCgnALGCountersEntry.setIndexNames(
    (0, "NAT-MIB", "natInstanceIndex"),
    (0, "CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGType"),
)
if mibBuilder.loadTexts:
    cNatCgnALGCountersEntry.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGCountersEntry.setDescription("An entry describes status and counters of a specific ALG type for a specific NAT instance.")
_CNatCgnALGType_Type = NatCgnALGType
_CNatCgnALGType_Object = MibTableColumn
cNatCgnALGType = _CNatCgnALGType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1, 1),
    _CNatCgnALGType_Type()
)
cNatCgnALGType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cNatCgnALGType.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGType.setDescription("This object indicates the ALG type which together with natInstanceIndex uniquely identifies the set of counters being reported.")


class _CNatCgnALGStatus_Type(Integer32):
    """Custom type cNatCgnALGStatus based on Integer32"""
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
        *(("notApplicable", 1),
          ("unSupported", 2),
          ("notEnabled", 3),
          ("enabled", 4))
    )


_CNatCgnALGStatus_Type.__name__ = "Integer32"
_CNatCgnALGStatus_Object = MibTableColumn
cNatCgnALGStatus = _CNatCgnALGStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1, 2),
    _CNatCgnALGStatus_Type()
)
cNatCgnALGStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnALGStatus.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGStatus.setDescription("This object indicates the status of this ALG type for this NAT instance. notApplicable: This ALG type is not relevant to this NAT instance. unSupported: This ALG type is relevant to this NAT instance, however it is not supported. notEnabled: This ALG is supported on this NAT instance, however it is not enabled in the configuration. enabled: This ALG is enabled on this NAT instance. The rest of the objects of this entry are valid only if the cNatCgnALGStatus is set to enabled.")
_CNatCgnALGMappingCreations_Type = Counter64
_CNatCgnALGMappingCreations_Object = MibTableColumn
cNatCgnALGMappingCreations = _CNatCgnALGMappingCreations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1, 3),
    _CNatCgnALGMappingCreations_Type()
)
cNatCgnALGMappingCreations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnALGMappingCreations.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGMappingCreations.setDescription("This object indicates the number of mappings created for this ALG.")
_CNatCgnALGMappingRemovals_Type = Counter64
_CNatCgnALGMappingRemovals_Object = MibTableColumn
cNatCgnALGMappingRemovals = _CNatCgnALGMappingRemovals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1, 4),
    _CNatCgnALGMappingRemovals_Type()
)
cNatCgnALGMappingRemovals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnALGMappingRemovals.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGMappingRemovals.setDescription("This object indicates the number of mappings removed which were created for this ALG. The number of active mappings for this ALG is equal to cNatCgnALGMappingCreations - cNatCgnALGMappingRemovals.")
_CNatCgnALGUnsupportedErrors_Type = Counter64
_CNatCgnALGUnsupportedErrors_Object = MibTableColumn
cNatCgnALGUnsupportedErrors = _CNatCgnALGUnsupportedErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1, 5),
    _CNatCgnALGUnsupportedErrors_Type()
)
cNatCgnALGUnsupportedErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnALGUnsupportedErrors.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGUnsupportedErrors.setDescription("This object indicates the number of application level messages/packets which could not be processed as they used options which are not yet supported. This does not include messages/packets that did not conform to the protocol.")
_CNatCgnALGProtocolErrors_Type = Counter64
_CNatCgnALGProtocolErrors_Object = MibTableColumn
cNatCgnALGProtocolErrors = _CNatCgnALGProtocolErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 1, 2, 3, 1, 6),
    _CNatCgnALGProtocolErrors_Type()
)
cNatCgnALGProtocolErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cNatCgnALGProtocolErrors.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGProtocolErrors.setDescription("This object indicates the number of application level messages/packets which could not be processed as they did not conform to the protocol.")
_CiscoNatCgnExtMIBConform_ObjectIdentity = ObjectIdentity
ciscoNatCgnExtMIBConform = _CiscoNatCgnExtMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2)
)
_CNatCgnMIBCompliances_ObjectIdentity = ObjectIdentity
cNatCgnMIBCompliances = _CNatCgnMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 1)
)
_CNatCgnMIBGroups_ObjectIdentity = ObjectIdentity
cNatCgnMIBGroups = _CNatCgnMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2)
)
natInstanceEntry.registerAugmentions(
    ("CISCO-NAT-CGN-EXT-MIB",
     "cNatCgnInstanceEntry")
)
cNatCgnInstanceEntry.setIndexNames(*natInstanceEntry.getIndexNames())
natCountersEntry.registerAugmentions(
    ("CISCO-NAT-CGN-EXT-MIB",
     "cNatCgnCounterEntry")
)
cNatCgnCounterEntry.setIndexNames(*natCountersEntry.getIndexNames())

# Managed Objects groups

cNatCgnConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 1)
)
cNatCgnConfigGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceType"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceInterface"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceVrf"))
)
if mibBuilder.loadTexts:
    cNatCgnConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnConfigGroup.setDescription("This group contains objects describing basic configuration elements of NAT instances.")

cNatCgnOptionConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 2)
)
cNatCgnOptionConfigGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceBehaviorType"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstancePoolingType"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceProtocolPortLimit"))
)
if mibBuilder.loadTexts:
    cNatCgnOptionConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnOptionConfigGroup.setDescription("This group contains objects describing optional configuration elements of NAT instances.")

cNatCgnCountersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 3)
)
cNatCgnCountersGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterNoMappingEntryDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterSourceIPOutOfRangeDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterEndPointFilteringDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterTCPSequenceDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterTCPMappingDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterCurrentPortAllocation"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageLowThreshold"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageClearLowThreshold"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageHighThreshold"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageClearHighThreshold"))
)
if mibBuilder.loadTexts:
    cNatCgnCountersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnCountersGroup.setDescription("This group contains objects describing counters and thresholds.")

cNatCgnSessionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 4)
)
cNatCgnSessionGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterSessionCreations"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterSessionRemovals"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterOutOfSessionDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterEndPointFilteringDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterSessionLimitDrops"))
)
if mibBuilder.loadTexts:
    cNatCgnSessionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnSessionGroup.setDescription("This group contains objects describing counters specific to session level tracking.")

cNatCgnBulkAllocGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 5)
)
cNatCgnBulkAllocGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceProtocolPortBulkAllocControl"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterAverageBulkPortUsage"))
)
if mibBuilder.loadTexts:
    cNatCgnBulkAllocGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnBulkAllocGroup.setDescription("This group contains objects describing configuration and statistics specific to bulk port allocation.")

cNatCgnNetflowLoggingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 6)
)
cNatCgnNetflowLoggingGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatMappingCreateRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatMappingDeleteRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatSessionCreateRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatSessionDeleteRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatNetflowPackets"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatNetflowPacketDrops"))
)
if mibBuilder.loadTexts:
    cNatCgnNetflowLoggingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnNetflowLoggingGroup.setDescription("This group contains objects describing counters of Netflow based logging.")

cNatCgnSyslogLoggingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 7)
)
cNatCgnSyslogLoggingGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatMappingCreateRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatMappingDeleteRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatSessionCreateRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatSessionDeleteRecords"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatSyslogPackets"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnLogStatSyslogPacketDrops"))
)
if mibBuilder.loadTexts:
    cNatCgnSyslogLoggingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnSyslogLoggingGroup.setDescription("This group contains objects describing counters of syslog based logging.")

cNatCgnFragmentsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 8)
)
cNatCgnFragmentsGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterFragmentPktsInToOutDrops"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterFragmentPktsOutToInDrops"))
)
if mibBuilder.loadTexts:
    cNatCgnFragmentsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnFragmentsGroup.setDescription("This group contains objects describing fragment related counters.")

cNatCgnALGCountersGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 9)
)
cNatCgnALGCountersGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGStatus"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGMappingCreations"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGMappingRemovals"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGUnsupportedErrors"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGProtocolErrors"))
)
if mibBuilder.loadTexts:
    cNatCgnALGCountersGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnALGCountersGroup.setDescription("This group contains objects describing counters related to ALG processing.")

cNatCgnServiceNameGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 11)
)
cNatCgnServiceNameGroup.setObjects(
    ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnInstanceServiceName")
)
if mibBuilder.loadTexts:
    cNatCgnServiceNameGroup.setStatus("current")
if mibBuilder.loadTexts:
    cNatCgnServiceNameGroup.setDescription("This group contains objects describing service related configuration elements")


# Notification objects

cNatCgnNotifPortUsageWatermarkLow = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 0, 1)
)
cNatCgnNotifPortUsageWatermarkLow.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterCurrentPortAllocation"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageLowThreshold"))
)
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkLow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkLow.setDescription("The device generates this notification when the value of cNatCgnCounterCurrentPortAllocation becomes lower than or equal to the value of cNatCgnCounterPortUsageLowThreshold. The device will not generate notification if cNatCgnCounterPortUsageLowThreshold is set to zero.")

cNatCgnNotifPortUsageWatermarkLowClear = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 0, 2)
)
cNatCgnNotifPortUsageWatermarkLowClear.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterCurrentPortAllocation"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageClearLowThreshold"))
)
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkLowClear.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkLowClear.setDescription("The device generates this notification when the value of cNatCgnCounterCurrentPortAllocation becomes higher than or equal to the value of cNatCgnCounterPortUsageClearLowThreshold and if cNatCgnNotifPortUsageWatermarkLow is already generated. The device will not generate notification if cNatCgnCounterPortUsageClearLowThreshold is set to zero.")

cNatCgnNotifPortUsageWatermarkHigh = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 0, 3)
)
cNatCgnNotifPortUsageWatermarkHigh.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterCurrentPortAllocation"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageHighThreshold"))
)
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkHigh.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkHigh.setDescription("The device generates this notification when the value of cNatCgnCounterCurrentPortAllocation becomes higher than or equal to the cNatCgnCounterPortUsageHighThreshold. The device will not generate notification if cNatCgnCounterPortUsageHighThreshold is set to zero.")

cNatCgnNotifPortUsageWatermarkHighClear = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 0, 4)
)
cNatCgnNotifPortUsageWatermarkHighClear.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterCurrentPortAllocation"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCounterPortUsageClearHighThreshold"))
)
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkHighClear.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNatCgnNotifPortUsageWatermarkHighClear.setDescription("The device generates this notification when the value of cNatCgnCounterCurrentPortAllocation becomes lower than or equal to the value of cNatCgnCounterPortUsageClearLowThreshold and if cNatCgnNotifPortUsageWatermarkHigh is already generated. The device will not generate notification if cNatCgnCounterPortUsageClearHighThreshold is set to zero.")


# Notifications groups

cNatCgnNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 2, 15)
)
cNatCgnNotificationsGroup.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnNotifPortUsageWatermarkLow"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnNotifPortUsageWatermarkLowClear"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnNotifPortUsageWatermarkHigh"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnNotifPortUsageWatermarkHighClear"))
)
if mibBuilder.loadTexts:
    cNatCgnNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNatCgnNotificationsGroup.setDescription("This group contains notifications supporting NAT instances.")


# Agent capabilities


# Module compliance

cNatCgnModuleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 818, 2, 1, 1)
)
cNatCgnModuleCompliance.setObjects(
      *(("CISCO-NAT-CGN-EXT-MIB", "cNatCgnConfigGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnCountersGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnNotificationsGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnOptionConfigGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnBulkAllocGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnSessionGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnNetflowLoggingGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnSyslogLoggingGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnFragmentsGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnALGCountersGroup"),
        ("CISCO-NAT-CGN-EXT-MIB", "cNatCgnServiceNameGroup"))
)
if mibBuilder.loadTexts:
    cNatCgnModuleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cNatCgnModuleCompliance.setDescription("This compliance statement specifies the minimal requirements an implementation must meet in order to claim full compliance with the definition of the CISCO-NAT-CGN-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NAT-CGN-EXT-MIB",
    **{"NatCgnInstanceType": NatCgnInstanceType,
       "NatCgnALGType": NatCgnALGType,
       "ciscoNatCgnExtMIB": ciscoNatCgnExtMIB,
       "ciscoNatCgnExtMIBNotifs": ciscoNatCgnExtMIBNotifs,
       "cNatCgnNotifPortUsageWatermarkLow": cNatCgnNotifPortUsageWatermarkLow,
       "cNatCgnNotifPortUsageWatermarkLowClear": cNatCgnNotifPortUsageWatermarkLowClear,
       "cNatCgnNotifPortUsageWatermarkHigh": cNatCgnNotifPortUsageWatermarkHigh,
       "cNatCgnNotifPortUsageWatermarkHighClear": cNatCgnNotifPortUsageWatermarkHighClear,
       "ciscoNatCgnExtMIBObjects": ciscoNatCgnExtMIBObjects,
       "cNatCgnInstanceTable": cNatCgnInstanceTable,
       "cNatCgnInstanceEntry": cNatCgnInstanceEntry,
       "cNatCgnInstanceType": cNatCgnInstanceType,
       "cNatCgnInstanceServiceName": cNatCgnInstanceServiceName,
       "cNatCgnInstanceVrf": cNatCgnInstanceVrf,
       "cNatCgnInstanceInterface": cNatCgnInstanceInterface,
       "cNatCgnInstanceBehaviorType": cNatCgnInstanceBehaviorType,
       "cNatCgnInstancePoolingType": cNatCgnInstancePoolingType,
       "cNatCgnInstanceProtocolPortLimit": cNatCgnInstanceProtocolPortLimit,
       "cNatCgnInstanceProtocolPortBulkAllocControl": cNatCgnInstanceProtocolPortBulkAllocControl,
       "cNatCgnCounters": cNatCgnCounters,
       "cNatCgnCounterTable": cNatCgnCounterTable,
       "cNatCgnCounterEntry": cNatCgnCounterEntry,
       "cNatCgnCounterSessionCreations": cNatCgnCounterSessionCreations,
       "cNatCgnCounterSessionRemovals": cNatCgnCounterSessionRemovals,
       "cNatCgnCounterOutOfSessionDrops": cNatCgnCounterOutOfSessionDrops,
       "cNatCgnCounterSessionLimitDrops": cNatCgnCounterSessionLimitDrops,
       "cNatCgnCounterNoMappingEntryDrops": cNatCgnCounterNoMappingEntryDrops,
       "cNatCgnCounterSourceIPOutOfRangeDrops": cNatCgnCounterSourceIPOutOfRangeDrops,
       "cNatCgnCounterEndPointFilteringDrops": cNatCgnCounterEndPointFilteringDrops,
       "cNatCgnCounterTCPSequenceDrops": cNatCgnCounterTCPSequenceDrops,
       "cNatCgnCounterTCPMappingDrops": cNatCgnCounterTCPMappingDrops,
       "cNatCgnCounterFragmentPktsInToOutDrops": cNatCgnCounterFragmentPktsInToOutDrops,
       "cNatCgnCounterFragmentPktsOutToInDrops": cNatCgnCounterFragmentPktsOutToInDrops,
       "cNatCgnCounterCurrentPortAllocation": cNatCgnCounterCurrentPortAllocation,
       "cNatCgnCounterPortUsageLowThreshold": cNatCgnCounterPortUsageLowThreshold,
       "cNatCgnCounterPortUsageClearLowThreshold": cNatCgnCounterPortUsageClearLowThreshold,
       "cNatCgnCounterPortUsageHighThreshold": cNatCgnCounterPortUsageHighThreshold,
       "cNatCgnCounterPortUsageClearHighThreshold": cNatCgnCounterPortUsageClearHighThreshold,
       "cNatCgnCounterAverageBulkPortUsage": cNatCgnCounterAverageBulkPortUsage,
       "cNatCgnLogStatTable": cNatCgnLogStatTable,
       "cNatCgnLogStatEntry": cNatCgnLogStatEntry,
       "cNatCgnLogStatMappingCreateRecords": cNatCgnLogStatMappingCreateRecords,
       "cNatCgnLogStatMappingDeleteRecords": cNatCgnLogStatMappingDeleteRecords,
       "cNatCgnLogStatSessionCreateRecords": cNatCgnLogStatSessionCreateRecords,
       "cNatCgnLogStatSessionDeleteRecords": cNatCgnLogStatSessionDeleteRecords,
       "cNatCgnLogStatNetflowPackets": cNatCgnLogStatNetflowPackets,
       "cNatCgnLogStatNetflowPacketDrops": cNatCgnLogStatNetflowPacketDrops,
       "cNatCgnLogStatSyslogPackets": cNatCgnLogStatSyslogPackets,
       "cNatCgnLogStatSyslogPacketDrops": cNatCgnLogStatSyslogPacketDrops,
       "cNatCgnALGCountersTable": cNatCgnALGCountersTable,
       "cNatCgnALGCountersEntry": cNatCgnALGCountersEntry,
       "cNatCgnALGType": cNatCgnALGType,
       "cNatCgnALGStatus": cNatCgnALGStatus,
       "cNatCgnALGMappingCreations": cNatCgnALGMappingCreations,
       "cNatCgnALGMappingRemovals": cNatCgnALGMappingRemovals,
       "cNatCgnALGUnsupportedErrors": cNatCgnALGUnsupportedErrors,
       "cNatCgnALGProtocolErrors": cNatCgnALGProtocolErrors,
       "ciscoNatCgnExtMIBConform": ciscoNatCgnExtMIBConform,
       "cNatCgnMIBCompliances": cNatCgnMIBCompliances,
       "cNatCgnModuleCompliance": cNatCgnModuleCompliance,
       "cNatCgnMIBGroups": cNatCgnMIBGroups,
       "cNatCgnConfigGroup": cNatCgnConfigGroup,
       "cNatCgnOptionConfigGroup": cNatCgnOptionConfigGroup,
       "cNatCgnCountersGroup": cNatCgnCountersGroup,
       "cNatCgnSessionGroup": cNatCgnSessionGroup,
       "cNatCgnBulkAllocGroup": cNatCgnBulkAllocGroup,
       "cNatCgnNetflowLoggingGroup": cNatCgnNetflowLoggingGroup,
       "cNatCgnSyslogLoggingGroup": cNatCgnSyslogLoggingGroup,
       "cNatCgnFragmentsGroup": cNatCgnFragmentsGroup,
       "cNatCgnALGCountersGroup": cNatCgnALGCountersGroup,
       "cNatCgnServiceNameGroup": cNatCgnServiceNameGroup,
       "cNatCgnNotificationsGroup": cNatCgnNotificationsGroup}
)
