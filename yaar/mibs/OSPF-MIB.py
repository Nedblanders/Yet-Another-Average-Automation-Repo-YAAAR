# SNMP MIB module (OSPF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\OSPF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:53 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ospf = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 14)
)
if mibBuilder.loadTexts:
    ospf.setRevisions(
        ("2006-11-10 00:00",
         "1995-01-20 12:25")
    )
if mibBuilder.loadTexts:
    ospf.setLastUpdated("200611100000Z")
if mibBuilder.loadTexts:
    ospf.setOrganization("IETF OSPF Working Group")
if mibBuilder.loadTexts:
    ospf.setContactInfo("WG E-Mail: ospf@ietf.org WG Chairs: acee@cisco.com rohit@gmail.com Editors: Dan Joyal Nortel 600 Technology Park Drive Billerica, MA 01821 djoyal@nortel.com Piotr Galecki Airvana 19 Alpha Road Chelmsford, MA 01824 pgalecki@airvana.com Spencer Giacalone CSFB Eleven Madison Ave New York, NY 10010-3629 spencer.giacalone@gmail.com")
if mibBuilder.loadTexts:
    ospf.setDescription("The MIB module to describe the OSPF Version 2 Protocol. Note that some objects in this MIB module may pose a significant security risk. Refer to the Security Considerations section in RFC 4750 for more information. Copyright (C) The IETF Trust (2006). This version of this MIB module is part of RFC 4750; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class AreaID(TextualConvention, IpAddress):
    status = "current"
    if mibBuilder.loadTexts:
        description = "An OSPF Area Identifier. Note that the Area ID, in OSPF, has the same format as an IP address, but has the function of defining a summarization point for link state advertisements."


class RouterID(TextualConvention, IpAddress):
    status = "current"
    if mibBuilder.loadTexts:
        description = "A OSPF Router Identifier. Note that the Router ID, in OSPF, has the same format as an IP address, but identifies the router independent of its IP address."


class Metric(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )

    if mibBuilder.loadTexts:
        description = "The OSPF internal metric. Note that the OSPF metric is defined as an unsigned value in the range."


class BigMetric(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )

    if mibBuilder.loadTexts:
        description = "The OSPF external metric."


class Status(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "An indication of the operability of an OSPF function or feature. For example, the status of an interface: 'enabled' indicates that it is willing to communicate with other OSPF routers, and 'disabled' indicates that it is not."


class PositiveInteger(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "A positive integer. Values in excess are precluded as unnecessary and prone to interoperability issues."


class HelloRange(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "The range of intervals in seconds on which Hello messages are exchanged."


class UpToMaxAge(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )

    if mibBuilder.loadTexts:
        description = "The values in seconds that one might find or configure for variables bounded by the maximum age of an LSA."


class DesignatedRouterPriority(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "The range of values defined for the priority of a system for becoming the designated router."


class TOSType(TextualConvention, Integer32):
    status = "current"
    displayHint = "d-0"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 30),
    )

    if mibBuilder.loadTexts:
        description = "Type of Service (TOS) is defined as a mapping to the IP Type of Service Flags as defined in the IP Forwarding Table MIB +-----+-----+-----+-----+-----+-----+-----+-----+ | | | | | PRECEDENCE | TYPE OF SERVICE | 0 | | | | | +-----+-----+-----+-----+-----+-----+-----+-----+ IP TOS IP TOS Field Policy Field Policy Contents Code Contents Code 0 0 0 0 ==> 0 0 0 0 1 ==> 2 0 0 1 0 ==> 4 0 0 1 1 ==> 6 0 1 0 0 ==> 8 0 1 0 1 ==> 10 0 1 1 0 ==> 12 0 1 1 1 ==> 14 1 0 0 0 ==> 16 1 0 0 1 ==> 18 1 0 1 0 ==> 20 1 0 1 1 ==> 22 1 1 0 0 ==> 24 1 1 0 1 ==> 26 1 1 1 0 ==> 28 1 1 1 1 ==> 30 The remaining values are left for future definition."


class OspfAuthenticationType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("none", 0),
          ("simplePassword", 1),
          ("md5", 2))
    )

    if mibBuilder.loadTexts:
        description = "The authentication type."


# MIB Managed Objects in the order of their OIDs

_OspfGeneralGroup_ObjectIdentity = ObjectIdentity
ospfGeneralGroup = _OspfGeneralGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 1)
)
_OspfRouterId_Type = RouterID
_OspfRouterId_Object = MibScalar
ospfRouterId = _OspfRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 1),
    _OspfRouterId_Type()
)
ospfRouterId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfRouterId.setReference("OSPF Version 2, C.1 Global parameters")
if mibBuilder.loadTexts:
    ospfRouterId.setDescription("A 32-bit integer uniquely identifying the router in the Autonomous System. By convention, to ensure uniqueness, this should default to the value of one of the router's IP interface addresses. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfAdminStat_Type = Status
_OspfAdminStat_Object = MibScalar
ospfAdminStat = _OspfAdminStat_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 2),
    _OspfAdminStat_Type()
)
ospfAdminStat.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfAdminStat.setStatus("current")
if mibBuilder.loadTexts:
    ospfAdminStat.setDescription("The administrative status of OSPF in the router. The value 'enabled' denotes that the OSPF Process is active on at least one interface; 'disabled' disables it on all interfaces. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfVersionNumber_Type(Integer32):
    """Custom type ospfVersionNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            2
        )
    )
    namedValues = NamedValues(
        ("version2", 2)
    )


_OspfVersionNumber_Type.__name__ = "Integer32"
_OspfVersionNumber_Object = MibScalar
ospfVersionNumber = _OspfVersionNumber_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 3),
    _OspfVersionNumber_Type()
)
ospfVersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    ospfVersionNumber.setReference("OSPF Version 2, Title")
if mibBuilder.loadTexts:
    ospfVersionNumber.setDescription("The current version number of the OSPF protocol is 2.")
_OspfAreaBdrRtrStatus_Type = TruthValue
_OspfAreaBdrRtrStatus_Object = MibScalar
ospfAreaBdrRtrStatus = _OspfAreaBdrRtrStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 4),
    _OspfAreaBdrRtrStatus_Type()
)
ospfAreaBdrRtrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaBdrRtrStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaBdrRtrStatus.setReference("OSPF Version 2, Section 3 Splitting the AS into Areas")
if mibBuilder.loadTexts:
    ospfAreaBdrRtrStatus.setDescription("A flag to note whether this router is an Area Border Router.")
_OspfASBdrRtrStatus_Type = TruthValue
_OspfASBdrRtrStatus_Object = MibScalar
ospfASBdrRtrStatus = _OspfASBdrRtrStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 5),
    _OspfASBdrRtrStatus_Type()
)
ospfASBdrRtrStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfASBdrRtrStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfASBdrRtrStatus.setReference("OSPF Version 2, Section 3.3 Classification of routers")
if mibBuilder.loadTexts:
    ospfASBdrRtrStatus.setDescription("A flag to note whether this router is configured as an Autonomous System Border Router. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfExternLsaCount_Type = Gauge32
_OspfExternLsaCount_Object = MibScalar
ospfExternLsaCount = _OspfExternLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 6),
    _OspfExternLsaCount_Type()
)
ospfExternLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExternLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfExternLsaCount.setReference("OSPF Version 2, Appendix A.4.5 AS external link advertisements")
if mibBuilder.loadTexts:
    ospfExternLsaCount.setDescription("The number of external (LS type-5) link state advertisements in the link state database.")
_OspfExternLsaCksumSum_Type = Integer32
_OspfExternLsaCksumSum_Object = MibScalar
ospfExternLsaCksumSum = _OspfExternLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 7),
    _OspfExternLsaCksumSum_Type()
)
ospfExternLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExternLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfExternLsaCksumSum.setDescription("The 32-bit sum of the LS checksums of the external link state advertisements contained in the link state database. This sum can be used to determine if there has been a change in a router's link state database and to compare the link state database of two routers. The value should be treated as unsigned when comparing two sums of checksums.")
_OspfTOSSupport_Type = TruthValue
_OspfTOSSupport_Object = MibScalar
ospfTOSSupport = _OspfTOSSupport_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 8),
    _OspfTOSSupport_Type()
)
ospfTOSSupport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfTOSSupport.setStatus("current")
if mibBuilder.loadTexts:
    ospfTOSSupport.setReference("OSPF Version 2, Appendix F.1.2 Optional TOS support")
if mibBuilder.loadTexts:
    ospfTOSSupport.setDescription("The router's support for type-of-service routing. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfOriginateNewLsas_Type = Counter32
_OspfOriginateNewLsas_Object = MibScalar
ospfOriginateNewLsas = _OspfOriginateNewLsas_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 9),
    _OspfOriginateNewLsas_Type()
)
ospfOriginateNewLsas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfOriginateNewLsas.setStatus("current")
if mibBuilder.loadTexts:
    ospfOriginateNewLsas.setDescription("The number of new link state advertisements that have been originated. This number is incremented each time the router originates a new LSA. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")
_OspfRxNewLsas_Type = Counter32
_OspfRxNewLsas_Object = MibScalar
ospfRxNewLsas = _OspfRxNewLsas_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 10),
    _OspfRxNewLsas_Type()
)
ospfRxNewLsas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfRxNewLsas.setStatus("current")
if mibBuilder.loadTexts:
    ospfRxNewLsas.setDescription("The number of link state advertisements received that are determined to be new instantiations. This number does not include newer instantiations of self-originated link state advertisements. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")


class _OspfExtLsdbLimit_Type(Integer32):
    """Custom type ospfExtLsdbLimit based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_OspfExtLsdbLimit_Type.__name__ = "Integer32"
_OspfExtLsdbLimit_Object = MibScalar
ospfExtLsdbLimit = _OspfExtLsdbLimit_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 11),
    _OspfExtLsdbLimit_Type()
)
ospfExtLsdbLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfExtLsdbLimit.setStatus("current")
if mibBuilder.loadTexts:
    ospfExtLsdbLimit.setDescription("The maximum number of non-default AS-external LSAs entries that can be stored in the link state database. If the value is -1, then there is no limit. When the number of non-default AS-external LSAs in a router's link state database reaches ospfExtLsdbLimit, the router enters overflow state. The router never holds more than ospfExtLsdbLimit non-default AS-external LSAs in its database. OspfExtLsdbLimit MUST be set identically in all routers attached to the OSPF backbone and/or any regular OSPF area (i.e., OSPF stub areas and NSSAs are excluded). This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfMulticastExtensions_Type(Integer32):
    """Custom type ospfMulticastExtensions based on Integer32"""
    defaultValue = 0


_OspfMulticastExtensions_Type.__name__ = "Integer32"
_OspfMulticastExtensions_Object = MibScalar
ospfMulticastExtensions = _OspfMulticastExtensions_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 12),
    _OspfMulticastExtensions_Type()
)
ospfMulticastExtensions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfMulticastExtensions.setStatus("current")
if mibBuilder.loadTexts:
    ospfMulticastExtensions.setDescription("A bit mask indicating whether the router is forwarding IP multicast (Class D) datagrams based on the algorithms defined in the multicast extensions to OSPF. Bit 0, if set, indicates that the router can forward IP multicast datagrams in the router's directly attached areas (called intra-area multicast routing). Bit 1, if set, indicates that the router can forward IP multicast datagrams between OSPF areas (called inter-area multicast routing). Bit 2, if set, indicates that the router can forward IP multicast datagrams between Autonomous Systems (called inter-AS multicast routing). Only certain combinations of bit settings are allowed, namely: 0 (no multicast forwarding is enabled), 1 (intra-area multicasting only), 3 (intra-area and inter-area multicasting), 5 (intra-area and inter-AS multicasting), and 7 (multicasting everywhere). By default, no multicast forwarding is enabled. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfExitOverflowInterval_Type(PositiveInteger):
    """Custom type ospfExitOverflowInterval based on PositiveInteger"""
    defaultValue = 0


_OspfExitOverflowInterval_Type.__name__ = "PositiveInteger"
_OspfExitOverflowInterval_Object = MibScalar
ospfExitOverflowInterval = _OspfExitOverflowInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 13),
    _OspfExitOverflowInterval_Type()
)
ospfExitOverflowInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfExitOverflowInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfExitOverflowInterval.setDescription("The number of seconds that, after entering OverflowState, a router will attempt to leave OverflowState. This allows the router to again originate non-default AS-external LSAs. When set to 0, the router will not leave overflow state until restarted. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfDemandExtensions_Type = TruthValue
_OspfDemandExtensions_Object = MibScalar
ospfDemandExtensions = _OspfDemandExtensions_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 14),
    _OspfDemandExtensions_Type()
)
ospfDemandExtensions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfDemandExtensions.setStatus("current")
if mibBuilder.loadTexts:
    ospfDemandExtensions.setReference("Extending OSPF to Support Demand Circuits")
if mibBuilder.loadTexts:
    ospfDemandExtensions.setDescription("The router's support for demand routing. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfRFC1583Compatibility_Type = TruthValue
_OspfRFC1583Compatibility_Object = MibScalar
ospfRFC1583Compatibility = _OspfRFC1583Compatibility_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 15),
    _OspfRFC1583Compatibility_Type()
)
ospfRFC1583Compatibility.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfRFC1583Compatibility.setStatus("current")
if mibBuilder.loadTexts:
    ospfRFC1583Compatibility.setReference("OSPF Version 2, Section 16.4.1 External path preferences")
if mibBuilder.loadTexts:
    ospfRFC1583Compatibility.setDescription("Indicates metrics used to choose among multiple AS-external LSAs. When RFC1583Compatibility is set to enabled, only cost will be used when choosing among multiple AS-external LSAs advertising the same destination. When RFC1583Compatibility is set to disabled, preference will be driven first by type of path using cost only to break ties. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfOpaqueLsaSupport_Type = TruthValue
_OspfOpaqueLsaSupport_Object = MibScalar
ospfOpaqueLsaSupport = _OspfOpaqueLsaSupport_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 16),
    _OspfOpaqueLsaSupport_Type()
)
ospfOpaqueLsaSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfOpaqueLsaSupport.setStatus("current")
if mibBuilder.loadTexts:
    ospfOpaqueLsaSupport.setReference("The OSPF Opaque LSA Option")
if mibBuilder.loadTexts:
    ospfOpaqueLsaSupport.setDescription("The router's support for Opaque LSA types.")
_OspfReferenceBandwidth_Type = Unsigned32
_OspfReferenceBandwidth_Object = MibScalar
ospfReferenceBandwidth = _OspfReferenceBandwidth_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 17),
    _OspfReferenceBandwidth_Type()
)
ospfReferenceBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfReferenceBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    ospfReferenceBandwidth.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    ospfReferenceBandwidth.setDescription("Reference bandwidth in kilobits/second for calculating default interface metrics. The default value is 100,000 KBPS (100 MBPS). This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfRestartSupport_Type(Integer32):
    """Custom type ospfRestartSupport based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("plannedOnly", 2),
          ("plannedAndUnplanned", 3))
    )


_OspfRestartSupport_Type.__name__ = "Integer32"
_OspfRestartSupport_Object = MibScalar
ospfRestartSupport = _OspfRestartSupport_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 18),
    _OspfRestartSupport_Type()
)
ospfRestartSupport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfRestartSupport.setStatus("current")
if mibBuilder.loadTexts:
    ospfRestartSupport.setDescription("The router's support for OSPF graceful restart. Options include: no restart support, only planned restarts, or both planned and unplanned restarts. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfRestartInterval_Type(Integer32):
    """Custom type ospfRestartInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )


_OspfRestartInterval_Type.__name__ = "Integer32"
_OspfRestartInterval_Object = MibScalar
ospfRestartInterval = _OspfRestartInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 19),
    _OspfRestartInterval_Type()
)
ospfRestartInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfRestartInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfRestartInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfRestartInterval.setDescription("Configured OSPF graceful restart timeout interval. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfRestartStrictLsaChecking_Type = TruthValue
_OspfRestartStrictLsaChecking_Object = MibScalar
ospfRestartStrictLsaChecking = _OspfRestartStrictLsaChecking_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 20),
    _OspfRestartStrictLsaChecking_Type()
)
ospfRestartStrictLsaChecking.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfRestartStrictLsaChecking.setStatus("current")
if mibBuilder.loadTexts:
    ospfRestartStrictLsaChecking.setDescription("Indicates if strict LSA checking is enabled for graceful restart. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")


class _OspfRestartStatus_Type(Integer32):
    """Custom type ospfRestartStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notRestarting", 1),
          ("plannedRestart", 2),
          ("unplannedRestart", 3))
    )


_OspfRestartStatus_Type.__name__ = "Integer32"
_OspfRestartStatus_Object = MibScalar
ospfRestartStatus = _OspfRestartStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 21),
    _OspfRestartStatus_Type()
)
ospfRestartStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfRestartStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfRestartStatus.setDescription("Current status of OSPF graceful restart.")
_OspfRestartAge_Type = Unsigned32
_OspfRestartAge_Object = MibScalar
ospfRestartAge = _OspfRestartAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 22),
    _OspfRestartAge_Type()
)
ospfRestartAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfRestartAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfRestartAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfRestartAge.setDescription("Remaining time in current OSPF graceful restart interval.")


class _OspfRestartExitReason_Type(Integer32):
    """Custom type ospfRestartExitReason based on Integer32"""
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
        *(("none", 1),
          ("inProgress", 2),
          ("completed", 3),
          ("timedOut", 4),
          ("topologyChanged", 5))
    )


_OspfRestartExitReason_Type.__name__ = "Integer32"
_OspfRestartExitReason_Object = MibScalar
ospfRestartExitReason = _OspfRestartExitReason_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 23),
    _OspfRestartExitReason_Type()
)
ospfRestartExitReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfRestartExitReason.setStatus("current")
if mibBuilder.loadTexts:
    ospfRestartExitReason.setDescription("Describes the outcome of the last attempt at a graceful restart. If the value is 'none', no restart has yet been attempted. If the value is 'inProgress', a restart attempt is currently underway.")
_OspfAsLsaCount_Type = Gauge32
_OspfAsLsaCount_Object = MibScalar
ospfAsLsaCount = _OspfAsLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 24),
    _OspfAsLsaCount_Type()
)
ospfAsLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsaCount.setDescription("The number of AS-scope link state advertisements in the AS-scope link state database.")
_OspfAsLsaCksumSum_Type = Unsigned32
_OspfAsLsaCksumSum_Object = MibScalar
ospfAsLsaCksumSum = _OspfAsLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 25),
    _OspfAsLsaCksumSum_Type()
)
ospfAsLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsaCksumSum.setDescription("The 32-bit unsigned sum of the LS checksums of the AS link state advertisements contained in the AS-scope link state database. This sum can be used to determine if there has been a change in a router's AS-scope link state database, and to compare the AS-scope link state database of two routers.")
_OspfStubRouterSupport_Type = TruthValue
_OspfStubRouterSupport_Object = MibScalar
ospfStubRouterSupport = _OspfStubRouterSupport_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 26),
    _OspfStubRouterSupport_Type()
)
ospfStubRouterSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfStubRouterSupport.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubRouterSupport.setReference("OSPF Stub Router Advertisement")
if mibBuilder.loadTexts:
    ospfStubRouterSupport.setDescription("The router's support for stub router functionality.")


class _OspfStubRouterAdvertisement_Type(Integer32):
    """Custom type ospfStubRouterAdvertisement based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("doNotAdvertise", 1),
          ("advertise", 2))
    )


_OspfStubRouterAdvertisement_Type.__name__ = "Integer32"
_OspfStubRouterAdvertisement_Object = MibScalar
ospfStubRouterAdvertisement = _OspfStubRouterAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 27),
    _OspfStubRouterAdvertisement_Type()
)
ospfStubRouterAdvertisement.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfStubRouterAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubRouterAdvertisement.setDescription("This object controls the advertisement of stub router LSAs by the router. The value doNotAdvertise will result in the advertisement of a standard router LSA and is the default value. This object is persistent and when written the entity SHOULD save the change to non-volatile storage.")
_OspfDiscontinuityTime_Type = TimeStamp
_OspfDiscontinuityTime_Object = MibScalar
ospfDiscontinuityTime = _OspfDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 14, 1, 28),
    _OspfDiscontinuityTime_Type()
)
ospfDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    ospfDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one of this MIB's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_OspfAreaTable_Object = MibTable
ospfAreaTable = _OspfAreaTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 2)
)
if mibBuilder.loadTexts:
    ospfAreaTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaTable.setReference("OSPF Version 2, Section 6 The Area Data Structure")
if mibBuilder.loadTexts:
    ospfAreaTable.setDescription("Information describing the configured parameters and cumulative statistics of the router's attached areas. The interfaces and virtual links are configured as part of these areas. Area 0.0.0.0, by definition, is the backbone area.")
_OspfAreaEntry_Object = MibTableRow
ospfAreaEntry = _OspfAreaEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1)
)
ospfAreaEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfAreaId"),
)
if mibBuilder.loadTexts:
    ospfAreaEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaEntry.setDescription("Information describing the configured parameters and cumulative statistics of one of the router's attached areas. The interfaces and virtual links are configured as part of these areas. Area 0.0.0.0, by definition, is the backbone area. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfAreaId_Type = AreaID
_OspfAreaId_Object = MibTableColumn
ospfAreaId = _OspfAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 1),
    _OspfAreaId_Type()
)
ospfAreaId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaId.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaId.setDescription("A 32-bit integer uniquely identifying an area. Area ID 0.0.0.0 is used for the OSPF backbone.")


class _OspfAuthType_Type(OspfAuthenticationType):
    """Custom type ospfAuthType based on OspfAuthenticationType"""
    defaultValue = 0


_OspfAuthType_Type.__name__ = "OspfAuthenticationType"
_OspfAuthType_Object = MibTableColumn
ospfAuthType = _OspfAuthType_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 2),
    _OspfAuthType_Type()
)
ospfAuthType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAuthType.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAuthType.setReference("OSPF Version 2, Appendix D Authentication")
if mibBuilder.loadTexts:
    ospfAuthType.setDescription("The authentication type specified for an area.")


class _OspfImportAsExtern_Type(Integer32):
    """Custom type ospfImportAsExtern based on Integer32"""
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
        *(("importExternal", 1),
          ("importNoExternal", 2),
          ("importNssa", 3))
    )


_OspfImportAsExtern_Type.__name__ = "Integer32"
_OspfImportAsExtern_Object = MibTableColumn
ospfImportAsExtern = _OspfImportAsExtern_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 3),
    _OspfImportAsExtern_Type()
)
ospfImportAsExtern.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfImportAsExtern.setStatus("current")
if mibBuilder.loadTexts:
    ospfImportAsExtern.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfImportAsExtern.setDescription("Indicates if an area is a stub area, NSSA, or standard area. Type-5 AS-external LSAs and type-11 Opaque LSAs are not imported into stub areas or NSSAs. NSSAs import AS-external data as type-7 LSAs")
_OspfSpfRuns_Type = Counter32
_OspfSpfRuns_Object = MibTableColumn
ospfSpfRuns = _OspfSpfRuns_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 4),
    _OspfSpfRuns_Type()
)
ospfSpfRuns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfSpfRuns.setStatus("current")
if mibBuilder.loadTexts:
    ospfSpfRuns.setDescription("The number of times that the intra-area route table has been calculated using this area's link state database. This is typically done using Dijkstra's algorithm. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")
_OspfAreaBdrRtrCount_Type = Gauge32
_OspfAreaBdrRtrCount_Object = MibTableColumn
ospfAreaBdrRtrCount = _OspfAreaBdrRtrCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 5),
    _OspfAreaBdrRtrCount_Type()
)
ospfAreaBdrRtrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaBdrRtrCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaBdrRtrCount.setDescription("The total number of Area Border Routers reachable within this area. This is initially zero and is calculated in each Shortest Path First (SPF) pass.")
_OspfAsBdrRtrCount_Type = Gauge32
_OspfAsBdrRtrCount_Object = MibTableColumn
ospfAsBdrRtrCount = _OspfAsBdrRtrCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 6),
    _OspfAsBdrRtrCount_Type()
)
ospfAsBdrRtrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsBdrRtrCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsBdrRtrCount.setDescription("The total number of Autonomous System Border Routers reachable within this area. This is initially zero and is calculated in each SPF pass.")
_OspfAreaLsaCount_Type = Gauge32
_OspfAreaLsaCount_Object = MibTableColumn
ospfAreaLsaCount = _OspfAreaLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 7),
    _OspfAreaLsaCount_Type()
)
ospfAreaLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCount.setDescription("The total number of link state advertisements in this area's link state database, excluding AS-external LSAs.")


class _OspfAreaLsaCksumSum_Type(Integer32):
    """Custom type ospfAreaLsaCksumSum based on Integer32"""
    defaultValue = 0


_OspfAreaLsaCksumSum_Type.__name__ = "Integer32"
_OspfAreaLsaCksumSum_Object = MibTableColumn
ospfAreaLsaCksumSum = _OspfAreaLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 8),
    _OspfAreaLsaCksumSum_Type()
)
ospfAreaLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCksumSum.setDescription("The 32-bit sum of the link state advertisements' LS checksums contained in this area's link state database. This sum excludes external (LS type-5) link state advertisements. The sum can be used to determine if there has been a change in a router's link state database, and to compare the link state database of two routers. The value should be treated as unsigned when comparing two sums of checksums.")


class _OspfAreaSummary_Type(Integer32):
    """Custom type ospfAreaSummary based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("noAreaSummary", 1),
          ("sendAreaSummary", 2))
    )


_OspfAreaSummary_Type.__name__ = "Integer32"
_OspfAreaSummary_Object = MibTableColumn
ospfAreaSummary = _OspfAreaSummary_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 9),
    _OspfAreaSummary_Type()
)
ospfAreaSummary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaSummary.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaSummary.setDescription("The variable ospfAreaSummary controls the import of summary LSAs into stub and NSSA areas. It has no effect on other areas. If it is noAreaSummary, the router will not originate summary LSAs into the stub or NSSA area. It will rely entirely on its default route. If it is sendAreaSummary, the router will both summarize and propagate summary LSAs.")
_OspfAreaStatus_Type = RowStatus
_OspfAreaStatus_Object = MibTableColumn
ospfAreaStatus = _OspfAreaStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 10),
    _OspfAreaStatus_Type()
)
ospfAreaStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfAreaNssaTranslatorRole_Type(Integer32):
    """Custom type ospfAreaNssaTranslatorRole based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("always", 1),
          ("candidate", 2))
    )


_OspfAreaNssaTranslatorRole_Type.__name__ = "Integer32"
_OspfAreaNssaTranslatorRole_Object = MibTableColumn
ospfAreaNssaTranslatorRole = _OspfAreaNssaTranslatorRole_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 11),
    _OspfAreaNssaTranslatorRole_Type()
)
ospfAreaNssaTranslatorRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorRole.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorRole.setDescription("Indicates an NSSA border router's ability to perform NSSA translation of type-7 LSAs into type-5 LSAs.")


class _OspfAreaNssaTranslatorState_Type(Integer32):
    """Custom type ospfAreaNssaTranslatorState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("elected", 2),
          ("disabled", 3))
    )


_OspfAreaNssaTranslatorState_Type.__name__ = "Integer32"
_OspfAreaNssaTranslatorState_Object = MibTableColumn
ospfAreaNssaTranslatorState = _OspfAreaNssaTranslatorState_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 12),
    _OspfAreaNssaTranslatorState_Type()
)
ospfAreaNssaTranslatorState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorState.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorState.setDescription("Indicates if and how an NSSA border router is performing NSSA translation of type-7 LSAs into type-5 LSAs. When this object is set to enabled, the NSSA Border router's OspfAreaNssaExtTranslatorRole has been set to always. When this object is set to elected, a candidate NSSA Border router is Translating type-7 LSAs into type-5. When this object is set to disabled, a candidate NSSA border router is NOT translating type-7 LSAs into type-5.")


class _OspfAreaNssaTranslatorStabilityInterval_Type(PositiveInteger):
    """Custom type ospfAreaNssaTranslatorStabilityInterval based on PositiveInteger"""
    defaultValue = 40


_OspfAreaNssaTranslatorStabilityInterval_Type.__name__ = "PositiveInteger"
_OspfAreaNssaTranslatorStabilityInterval_Object = MibTableColumn
ospfAreaNssaTranslatorStabilityInterval = _OspfAreaNssaTranslatorStabilityInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 13),
    _OspfAreaNssaTranslatorStabilityInterval_Type()
)
ospfAreaNssaTranslatorStabilityInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorStabilityInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorStabilityInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorStabilityInterval.setDescription("The number of seconds after an elected translator determines its services are no longer required, that it should continue to perform its translation duties.")
_OspfAreaNssaTranslatorEvents_Type = Counter32
_OspfAreaNssaTranslatorEvents_Object = MibTableColumn
ospfAreaNssaTranslatorEvents = _OspfAreaNssaTranslatorEvents_Object(
    (1, 3, 6, 1, 2, 1, 14, 2, 1, 14),
    _OspfAreaNssaTranslatorEvents_Type()
)
ospfAreaNssaTranslatorEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaNssaTranslatorEvents.setDescription("Indicates the number of translator state changes that have occurred since the last boot-up. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")
_OspfStubAreaTable_Object = MibTable
ospfStubAreaTable = _OspfStubAreaTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 3)
)
if mibBuilder.loadTexts:
    ospfStubAreaTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubAreaTable.setReference("OSPF Version 2, Appendix C.2, Area Parameters")
if mibBuilder.loadTexts:
    ospfStubAreaTable.setDescription("The set of metrics that will be advertised by a default Area Border Router into a stub area.")
_OspfStubAreaEntry_Object = MibTableRow
ospfStubAreaEntry = _OspfStubAreaEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 3, 1)
)
ospfStubAreaEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfStubAreaId"),
    (0, "OSPF-MIB", "ospfStubTOS"),
)
if mibBuilder.loadTexts:
    ospfStubAreaEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubAreaEntry.setReference("OSPF Version 2, Appendix C.2, Area Parameters")
if mibBuilder.loadTexts:
    ospfStubAreaEntry.setDescription("The metric for a given Type of Service that will be advertised by a default Area Border Router into a stub area. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfStubAreaId_Type = AreaID
_OspfStubAreaId_Object = MibTableColumn
ospfStubAreaId = _OspfStubAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 3, 1, 1),
    _OspfStubAreaId_Type()
)
ospfStubAreaId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfStubAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubAreaId.setDescription("The 32-bit identifier for the stub area. On creation, this can be derived from the instance.")
_OspfStubTOS_Type = TOSType
_OspfStubTOS_Object = MibTableColumn
ospfStubTOS = _OspfStubTOS_Object(
    (1, 3, 6, 1, 2, 1, 14, 3, 1, 2),
    _OspfStubTOS_Type()
)
ospfStubTOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfStubTOS.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubTOS.setDescription("The Type of Service associated with the metric. On creation, this can be derived from the instance.")
_OspfStubMetric_Type = BigMetric
_OspfStubMetric_Object = MibTableColumn
ospfStubMetric = _OspfStubMetric_Object(
    (1, 3, 6, 1, 2, 1, 14, 3, 1, 3),
    _OspfStubMetric_Type()
)
ospfStubMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfStubMetric.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubMetric.setDescription("The metric value applied at the indicated Type of Service. By default, this equals the least metric at the Type of Service among the interfaces to other areas.")
_OspfStubStatus_Type = RowStatus
_OspfStubStatus_Object = MibTableColumn
ospfStubStatus = _OspfStubStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 3, 1, 4),
    _OspfStubStatus_Type()
)
ospfStubStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfStubStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfStubMetricType_Type(Integer32):
    """Custom type ospfStubMetricType based on Integer32"""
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
        *(("ospfMetric", 1),
          ("comparableCost", 2),
          ("nonComparable", 3))
    )


_OspfStubMetricType_Type.__name__ = "Integer32"
_OspfStubMetricType_Object = MibTableColumn
ospfStubMetricType = _OspfStubMetricType_Object(
    (1, 3, 6, 1, 2, 1, 14, 3, 1, 5),
    _OspfStubMetricType_Type()
)
ospfStubMetricType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfStubMetricType.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubMetricType.setDescription("This variable displays the type of metric advertised as a default route.")
_OspfLsdbTable_Object = MibTable
ospfLsdbTable = _OspfLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 4)
)
if mibBuilder.loadTexts:
    ospfLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbTable.setReference("OSPF Version 2, Section 12 Link State Advertisements")
if mibBuilder.loadTexts:
    ospfLsdbTable.setDescription("The OSPF Process's link state database (LSDB). The LSDB contains the link state advertisements from throughout the areas that the device is attached to.")
_OspfLsdbEntry_Object = MibTableRow
ospfLsdbEntry = _OspfLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1)
)
ospfLsdbEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfLsdbAreaId"),
    (0, "OSPF-MIB", "ospfLsdbType"),
    (0, "OSPF-MIB", "ospfLsdbLsid"),
    (0, "OSPF-MIB", "ospfLsdbRouterId"),
)
if mibBuilder.loadTexts:
    ospfLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbEntry.setDescription("A single link state advertisement.")
_OspfLsdbAreaId_Type = AreaID
_OspfLsdbAreaId_Object = MibTableColumn
ospfLsdbAreaId = _OspfLsdbAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 1),
    _OspfLsdbAreaId_Type()
)
ospfLsdbAreaId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbAreaId.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfLsdbAreaId.setDescription("The 32-bit identifier of the area from which the LSA was received.")


class _OspfLsdbType_Type(Integer32):
    """Custom type ospfLsdbType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("routerLink", 1),
          ("networkLink", 2),
          ("summaryLink", 3),
          ("asSummaryLink", 4),
          ("asExternalLink", 5),
          ("multicastLink", 6),
          ("nssaExternalLink", 7),
          ("areaOpaqueLink", 10))
    )


_OspfLsdbType_Type.__name__ = "Integer32"
_OspfLsdbType_Object = MibTableColumn
ospfLsdbType = _OspfLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 2),
    _OspfLsdbType_Type()
)
ospfLsdbType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbType.setReference("OSPF Version 2, Appendix A.4.1 The Link State Advertisement header")
if mibBuilder.loadTexts:
    ospfLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format. Note: External link state advertisements are permitted for backward compatibility, but should be displayed in the ospfAsLsdbTable rather than here.")
_OspfLsdbLsid_Type = IpAddress
_OspfLsdbLsid_Object = MibTableColumn
ospfLsdbLsid = _OspfLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 3),
    _OspfLsdbLsid_Type()
)
ospfLsdbLsid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbLsid.setReference("OSPF Version 2, Section 12.1.4 Link State ID")
if mibBuilder.loadTexts:
    ospfLsdbLsid.setDescription("The Link State ID is an LS Type Specific field containing either a Router ID or an IP address; it identifies the piece of the routing domain that is being described by the advertisement.")
_OspfLsdbRouterId_Type = RouterID
_OspfLsdbRouterId_Object = MibTableColumn
ospfLsdbRouterId = _OspfLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 4),
    _OspfLsdbRouterId_Type()
)
ospfLsdbRouterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbRouterId.setReference("OSPF Version 2, Appendix C.1 Global parameters")
if mibBuilder.loadTexts:
    ospfLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_OspfLsdbSequence_Type = Integer32
_OspfLsdbSequence_Object = MibTableColumn
ospfLsdbSequence = _OspfLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 5),
    _OspfLsdbSequence_Type()
)
ospfLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbSequence.setReference("OSPF Version 2, Section 12.1.6 LS sequence number")
if mibBuilder.loadTexts:
    ospfLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It starts with the value '80000001'h, or -'7FFFFFFF'h, and increments until '7FFFFFFF'h. Thus, a typical sequence number will be very negative. It is used to detect old and duplicate Link State Advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_OspfLsdbAge_Type = Integer32
_OspfLsdbAge_Object = MibTableColumn
ospfLsdbAge = _OspfLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 6),
    _OspfLsdbAge_Type()
)
ospfLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfLsdbAge.setReference("OSPF Version 2, Section 12.1.1 LS age")
if mibBuilder.loadTexts:
    ospfLsdbAge.setDescription("This field is the age of the link state advertisement in seconds.")
_OspfLsdbChecksum_Type = Integer32
_OspfLsdbChecksum_Object = MibTableColumn
ospfLsdbChecksum = _OspfLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 7),
    _OspfLsdbChecksum_Type()
)
ospfLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7 LS checksum")
if mibBuilder.loadTexts:
    ospfLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _OspfLsdbAdvertisement_Type(OctetString):
    """Custom type ospfLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_OspfLsdbAdvertisement_Type.__name__ = "OctetString"
_OspfLsdbAdvertisement_Object = MibTableColumn
ospfLsdbAdvertisement = _OspfLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 14, 4, 1, 8),
    _OspfLsdbAdvertisement_Type()
)
ospfLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbAdvertisement.setReference("OSPF Version 2, Section 12 Link State Advertisements")
if mibBuilder.loadTexts:
    ospfLsdbAdvertisement.setDescription("The entire link state advertisement, including its header. Note that for variable length LSAs, SNMP agents may not be able to return the largest string size.")
_OspfAreaRangeTable_Object = MibTable
ospfAreaRangeTable = _OspfAreaRangeTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 5)
)
if mibBuilder.loadTexts:
    ospfAreaRangeTable.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeTable.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaRangeTable.setDescription("The Address Range Table acts as an adjunct to the Area Table. It describes those Address Range Summaries that are configured to be propagated from an Area to reduce the amount of information about it that is known beyond its borders. It contains a set of IP address ranges specified by an IP address/IP network mask pair. For example, class B address range of X.X.X.X with a network mask of 255.255.0.0 includes all IP addresses from X.X.0.0 to X.X.255.255. Note that this table is obsoleted and is replaced by the Area Aggregate Table.")
_OspfAreaRangeEntry_Object = MibTableRow
ospfAreaRangeEntry = _OspfAreaRangeEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 5, 1)
)
ospfAreaRangeEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfAreaRangeAreaId"),
    (0, "OSPF-MIB", "ospfAreaRangeNet"),
)
if mibBuilder.loadTexts:
    ospfAreaRangeEntry.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeEntry.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaRangeEntry.setDescription("A single area address range. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfAreaRangeAreaId_Type = AreaID
_OspfAreaRangeAreaId_Object = MibTableColumn
ospfAreaRangeAreaId = _OspfAreaRangeAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 5, 1, 1),
    _OspfAreaRangeAreaId_Type()
)
ospfAreaRangeAreaId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaRangeAreaId.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeAreaId.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaRangeAreaId.setDescription("The area that the address range is to be found within.")
_OspfAreaRangeNet_Type = IpAddress
_OspfAreaRangeNet_Object = MibTableColumn
ospfAreaRangeNet = _OspfAreaRangeNet_Object(
    (1, 3, 6, 1, 2, 1, 14, 5, 1, 2),
    _OspfAreaRangeNet_Type()
)
ospfAreaRangeNet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaRangeNet.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeNet.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaRangeNet.setDescription("The IP address of the net or subnet indicated by the range.")
_OspfAreaRangeMask_Type = IpAddress
_OspfAreaRangeMask_Object = MibTableColumn
ospfAreaRangeMask = _OspfAreaRangeMask_Object(
    (1, 3, 6, 1, 2, 1, 14, 5, 1, 3),
    _OspfAreaRangeMask_Type()
)
ospfAreaRangeMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaRangeMask.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeMask.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaRangeMask.setDescription("The subnet mask that pertains to the net or subnet.")
_OspfAreaRangeStatus_Type = RowStatus
_OspfAreaRangeStatus_Object = MibTableColumn
ospfAreaRangeStatus = _OspfAreaRangeStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 5, 1, 4),
    _OspfAreaRangeStatus_Type()
)
ospfAreaRangeStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaRangeStatus.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfAreaRangeEffect_Type(Integer32):
    """Custom type ospfAreaRangeEffect based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("advertiseMatching", 1),
          ("doNotAdvertiseMatching", 2))
    )


_OspfAreaRangeEffect_Type.__name__ = "Integer32"
_OspfAreaRangeEffect_Object = MibTableColumn
ospfAreaRangeEffect = _OspfAreaRangeEffect_Object(
    (1, 3, 6, 1, 2, 1, 14, 5, 1, 5),
    _OspfAreaRangeEffect_Type()
)
ospfAreaRangeEffect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaRangeEffect.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeEffect.setDescription("Subnets subsumed by ranges either trigger the advertisement of the indicated summary (advertiseMatching) or result in the subnet's not being advertised at all outside the area.")
_OspfHostTable_Object = MibTable
ospfHostTable = _OspfHostTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 6)
)
if mibBuilder.loadTexts:
    ospfHostTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostTable.setReference("OSPF Version 2, Appendix C.7 Host route parameters")
if mibBuilder.loadTexts:
    ospfHostTable.setDescription("The Host/Metric Table indicates what hosts are directly attached to the router, what metrics and types of service should be advertised for them, and what areas they are found within.")
_OspfHostEntry_Object = MibTableRow
ospfHostEntry = _OspfHostEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1)
)
ospfHostEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfHostIpAddress"),
    (0, "OSPF-MIB", "ospfHostTOS"),
)
if mibBuilder.loadTexts:
    ospfHostEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostEntry.setDescription("A metric to be advertised, for a given type of service, when a given host is reachable. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfHostIpAddress_Type = IpAddress
_OspfHostIpAddress_Object = MibTableColumn
ospfHostIpAddress = _OspfHostIpAddress_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1, 1),
    _OspfHostIpAddress_Type()
)
ospfHostIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfHostIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostIpAddress.setReference("OSPF Version 2, Appendix C.7 Host route parameters")
if mibBuilder.loadTexts:
    ospfHostIpAddress.setDescription("The IP address of the host.")
_OspfHostTOS_Type = TOSType
_OspfHostTOS_Object = MibTableColumn
ospfHostTOS = _OspfHostTOS_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1, 2),
    _OspfHostTOS_Type()
)
ospfHostTOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfHostTOS.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostTOS.setReference("OSPF Version 2, Appendix C.7 Host route parameters")
if mibBuilder.loadTexts:
    ospfHostTOS.setDescription("The Type of Service of the route being configured.")
_OspfHostMetric_Type = Metric
_OspfHostMetric_Object = MibTableColumn
ospfHostMetric = _OspfHostMetric_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1, 3),
    _OspfHostMetric_Type()
)
ospfHostMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfHostMetric.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostMetric.setReference("OSPF Version 2, Appendix C.7 Host route parameters")
if mibBuilder.loadTexts:
    ospfHostMetric.setDescription("The metric to be advertised.")
_OspfHostStatus_Type = RowStatus
_OspfHostStatus_Object = MibTableColumn
ospfHostStatus = _OspfHostStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1, 4),
    _OspfHostStatus_Type()
)
ospfHostStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfHostStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")
_OspfHostAreaID_Type = AreaID
_OspfHostAreaID_Object = MibTableColumn
ospfHostAreaID = _OspfHostAreaID_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1, 5),
    _OspfHostAreaID_Type()
)
ospfHostAreaID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfHostAreaID.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfHostAreaID.setReference("OSPF Version 2, Appendix C.7 Host parameters")
if mibBuilder.loadTexts:
    ospfHostAreaID.setDescription("The OSPF area to which the host belongs. Deprecated by ospfHostCfgAreaID.")
_OspfHostCfgAreaID_Type = AreaID
_OspfHostCfgAreaID_Object = MibTableColumn
ospfHostCfgAreaID = _OspfHostCfgAreaID_Object(
    (1, 3, 6, 1, 2, 1, 14, 6, 1, 6),
    _OspfHostCfgAreaID_Type()
)
ospfHostCfgAreaID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfHostCfgAreaID.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostCfgAreaID.setReference("OSPF Version 2, Appendix C.7 Host parameters")
if mibBuilder.loadTexts:
    ospfHostCfgAreaID.setDescription("To configure the OSPF area to which the host belongs.")
_OspfIfTable_Object = MibTable
ospfIfTable = _OspfIfTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 7)
)
if mibBuilder.loadTexts:
    ospfIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfTable.setReference("OSPF Version 2, Appendix C.3 Router interface parameters")
if mibBuilder.loadTexts:
    ospfIfTable.setDescription("The OSPF Interface Table describes the interfaces from the viewpoint of OSPF. It augments the ipAddrTable with OSPF specific information.")
_OspfIfEntry_Object = MibTableRow
ospfIfEntry = _OspfIfEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1)
)
ospfIfEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfIfIpAddress"),
    (0, "OSPF-MIB", "ospfAddressLessIf"),
)
if mibBuilder.loadTexts:
    ospfIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfEntry.setDescription("The OSPF interface entry describes one interface from the viewpoint of OSPF. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfIfIpAddress_Type = IpAddress
_OspfIfIpAddress_Object = MibTableColumn
ospfIfIpAddress = _OspfIfIpAddress_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 1),
    _OspfIfIpAddress_Type()
)
ospfIfIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfIpAddress.setDescription("The IP address of this OSPF interface.")
_OspfAddressLessIf_Type = InterfaceIndexOrZero
_OspfAddressLessIf_Object = MibTableColumn
ospfAddressLessIf = _OspfAddressLessIf_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 2),
    _OspfAddressLessIf_Type()
)
ospfAddressLessIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAddressLessIf.setStatus("current")
if mibBuilder.loadTexts:
    ospfAddressLessIf.setDescription("For the purpose of easing the instancing of addressed and addressless interfaces; this variable takes the value 0 on interfaces with IP addresses and the corresponding value of ifIndex for interfaces having no IP address.")


class _OspfIfAreaId_Type(AreaID):
    """Custom type ospfIfAreaId based on AreaID"""
    defaultHexValue = "00000000"


_OspfIfAreaId_Type.__name__ = "AreaID"
_OspfIfAreaId_Object = MibTableColumn
ospfIfAreaId = _OspfIfAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 3),
    _OspfIfAreaId_Type()
)
ospfIfAreaId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfAreaId.setDescription("A 32-bit integer uniquely identifying the area to which the interface connects. Area ID 0.0.0.0 is used for the OSPF backbone.")


class _OspfIfType_Type(Integer32):
    """Custom type ospfIfType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              5)
        )
    )
    namedValues = NamedValues(
        *(("broadcast", 1),
          ("nbma", 2),
          ("pointToPoint", 3),
          ("pointToMultipoint", 5))
    )


_OspfIfType_Type.__name__ = "Integer32"
_OspfIfType_Object = MibTableColumn
ospfIfType = _OspfIfType_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 4),
    _OspfIfType_Type()
)
ospfIfType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfType.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfType.setDescription("The OSPF interface type. By way of a default, this field may be intuited from the corresponding value of ifType. Broadcast LANs, such as Ethernet and IEEE 802.5, take the value 'broadcast', X.25 and similar technologies take the value 'nbma', and links that are definitively point to point take the value 'pointToPoint'.")


class _OspfIfAdminStat_Type(Status):
    """Custom type ospfIfAdminStat based on Status"""
    defaultValue = 1


_OspfIfAdminStat_Type.__name__ = "Status"
_OspfIfAdminStat_Object = MibTableColumn
ospfIfAdminStat = _OspfIfAdminStat_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 5),
    _OspfIfAdminStat_Type()
)
ospfIfAdminStat.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfAdminStat.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfAdminStat.setDescription("The OSPF interface's administrative status. The value formed on the interface, and the interface will be advertised as an internal route to some area. The value 'disabled' denotes that the interface is external to OSPF.")


class _OspfIfRtrPriority_Type(DesignatedRouterPriority):
    """Custom type ospfIfRtrPriority based on DesignatedRouterPriority"""
    defaultValue = 1


_OspfIfRtrPriority_Type.__name__ = "DesignatedRouterPriority"
_OspfIfRtrPriority_Object = MibTableColumn
ospfIfRtrPriority = _OspfIfRtrPriority_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 6),
    _OspfIfRtrPriority_Type()
)
ospfIfRtrPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfRtrPriority.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfRtrPriority.setDescription("The priority of this interface. Used in multi-access networks, this field is used in the designated router election algorithm. The value 0 signifies that the router is not eligible to become the designated router on this particular network. In the event of a tie in this value, routers will use their Router ID as a tie breaker.")


class _OspfIfTransitDelay_Type(UpToMaxAge):
    """Custom type ospfIfTransitDelay based on UpToMaxAge"""
    defaultValue = 1


_OspfIfTransitDelay_Type.__name__ = "UpToMaxAge"
_OspfIfTransitDelay_Object = MibTableColumn
ospfIfTransitDelay = _OspfIfTransitDelay_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 7),
    _OspfIfTransitDelay_Type()
)
ospfIfTransitDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfTransitDelay.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfTransitDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfIfTransitDelay.setDescription("The estimated number of seconds it takes to transmit a link state update packet over this interface. Note that the minimal value SHOULD be 1 second.")


class _OspfIfRetransInterval_Type(UpToMaxAge):
    """Custom type ospfIfRetransInterval based on UpToMaxAge"""
    defaultValue = 5


_OspfIfRetransInterval_Type.__name__ = "UpToMaxAge"
_OspfIfRetransInterval_Object = MibTableColumn
ospfIfRetransInterval = _OspfIfRetransInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 8),
    _OspfIfRetransInterval_Type()
)
ospfIfRetransInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfRetransInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfRetransInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfIfRetransInterval.setDescription("The number of seconds between link state advertisement retransmissions, for adjacencies belonging to this interface. This value is also used when retransmitting database description and Link State request packets. Note that minimal value SHOULD be 1 second.")


class _OspfIfHelloInterval_Type(HelloRange):
    """Custom type ospfIfHelloInterval based on HelloRange"""
    defaultValue = 10


_OspfIfHelloInterval_Type.__name__ = "HelloRange"
_OspfIfHelloInterval_Object = MibTableColumn
ospfIfHelloInterval = _OspfIfHelloInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 9),
    _OspfIfHelloInterval_Type()
)
ospfIfHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfIfHelloInterval.setDescription("The length of time, in seconds, between the Hello packets that the router sends on the interface. This value must be the same for all routers attached to a common network.")


class _OspfIfRtrDeadInterval_Type(PositiveInteger):
    """Custom type ospfIfRtrDeadInterval based on PositiveInteger"""
    defaultValue = 40


_OspfIfRtrDeadInterval_Type.__name__ = "PositiveInteger"
_OspfIfRtrDeadInterval_Object = MibTableColumn
ospfIfRtrDeadInterval = _OspfIfRtrDeadInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 10),
    _OspfIfRtrDeadInterval_Type()
)
ospfIfRtrDeadInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfRtrDeadInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfRtrDeadInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfIfRtrDeadInterval.setDescription("The number of seconds that a router's Hello packets have not been seen before its neighbors declare the router down. This should be some multiple of the Hello interval. This value must be the same for all routers attached to a common network.")


class _OspfIfPollInterval_Type(PositiveInteger):
    """Custom type ospfIfPollInterval based on PositiveInteger"""
    defaultValue = 120


_OspfIfPollInterval_Type.__name__ = "PositiveInteger"
_OspfIfPollInterval_Object = MibTableColumn
ospfIfPollInterval = _OspfIfPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 11),
    _OspfIfPollInterval_Type()
)
ospfIfPollInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfPollInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfIfPollInterval.setDescription("The larger time interval, in seconds, between the Hello packets sent to an inactive non-broadcast multi-access neighbor.")


class _OspfIfState_Type(Integer32):
    """Custom type ospfIfState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("loopback", 2),
          ("waiting", 3),
          ("pointToPoint", 4),
          ("designatedRouter", 5),
          ("backupDesignatedRouter", 6),
          ("otherDesignatedRouter", 7))
    )


_OspfIfState_Type.__name__ = "Integer32"
_OspfIfState_Object = MibTableColumn
ospfIfState = _OspfIfState_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 12),
    _OspfIfState_Type()
)
ospfIfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfState.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfState.setDescription("The OSPF Interface State.")


class _OspfIfDesignatedRouter_Type(IpAddress):
    """Custom type ospfIfDesignatedRouter based on IpAddress"""
    defaultHexValue = "00000000"


_OspfIfDesignatedRouter_Type.__name__ = "IpAddress"
_OspfIfDesignatedRouter_Object = MibTableColumn
ospfIfDesignatedRouter = _OspfIfDesignatedRouter_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 13),
    _OspfIfDesignatedRouter_Type()
)
ospfIfDesignatedRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfDesignatedRouter.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfDesignatedRouter.setDescription("The IP address of the designated router.")


class _OspfIfBackupDesignatedRouter_Type(IpAddress):
    """Custom type ospfIfBackupDesignatedRouter based on IpAddress"""
    defaultHexValue = "00000000"


_OspfIfBackupDesignatedRouter_Type.__name__ = "IpAddress"
_OspfIfBackupDesignatedRouter_Object = MibTableColumn
ospfIfBackupDesignatedRouter = _OspfIfBackupDesignatedRouter_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 14),
    _OspfIfBackupDesignatedRouter_Type()
)
ospfIfBackupDesignatedRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfBackupDesignatedRouter.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfBackupDesignatedRouter.setDescription("The IP address of the backup designated router.")
_OspfIfEvents_Type = Counter32
_OspfIfEvents_Object = MibTableColumn
ospfIfEvents = _OspfIfEvents_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 15),
    _OspfIfEvents_Type()
)
ospfIfEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfEvents.setDescription("The number of times this OSPF interface has changed its state or an error has occurred. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")


class _OspfIfAuthKey_Type(OctetString):
    """Custom type ospfIfAuthKey based on OctetString"""
    defaultHexValue = "0000000000000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_OspfIfAuthKey_Type.__name__ = "OctetString"
_OspfIfAuthKey_Object = MibTableColumn
ospfIfAuthKey = _OspfIfAuthKey_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 16),
    _OspfIfAuthKey_Type()
)
ospfIfAuthKey.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfAuthKey.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfAuthKey.setReference("OSPF Version 2, Section 9 The Interface Data Structure")
if mibBuilder.loadTexts:
    ospfIfAuthKey.setDescription("The cleartext password used as an OSPF authentication key when simplePassword security is enabled. This object does not access any OSPF cryptogaphic (e.g., MD5) authentication key under any circumstance. If the key length is shorter than 8 octets, the agent will left adjust and zero fill to 8 octets. Unauthenticated interfaces need no authentication key, and simple password authentication cannot use a key of more than 8 octets. Note that the use of simplePassword authentication is NOT recommended when there is concern regarding attack upon the OSPF system. SimplePassword authentication is only sufficient to protect against accidental misconfigurations because it re-uses cleartext passwords [RFC1704]. When read, ospfIfAuthKey always returns an octet string of length zero.")
_OspfIfStatus_Type = RowStatus
_OspfIfStatus_Object = MibTableColumn
ospfIfStatus = _OspfIfStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 17),
    _OspfIfStatus_Type()
)
ospfIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfIfMulticastForwarding_Type(Integer32):
    """Custom type ospfIfMulticastForwarding based on Integer32"""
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
        *(("blocked", 1),
          ("multicast", 2),
          ("unicast", 3))
    )


_OspfIfMulticastForwarding_Type.__name__ = "Integer32"
_OspfIfMulticastForwarding_Object = MibTableColumn
ospfIfMulticastForwarding = _OspfIfMulticastForwarding_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 18),
    _OspfIfMulticastForwarding_Type()
)
ospfIfMulticastForwarding.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfMulticastForwarding.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMulticastForwarding.setDescription("The way multicasts should be forwarded on this interface: not forwarded, forwarded as data link multicasts, or forwarded as data link unicasts. Data link multicasting is not meaningful on point-to-point and NBMA interfaces, and setting ospfMulticastForwarding to 0 effectively disables all multicast forwarding.")


class _OspfIfDemand_Type(TruthValue):
    """Custom type ospfIfDemand based on TruthValue"""
    defaultValue = 2


_OspfIfDemand_Type.__name__ = "TruthValue"
_OspfIfDemand_Object = MibTableColumn
ospfIfDemand = _OspfIfDemand_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 19),
    _OspfIfDemand_Type()
)
ospfIfDemand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfDemand.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfDemand.setDescription("Indicates whether Demand OSPF procedures (hello suppression to FULL neighbors and setting the DoNotAge flag on propagated LSAs) should be performed on this interface.")


class _OspfIfAuthType_Type(OspfAuthenticationType):
    """Custom type ospfIfAuthType based on OspfAuthenticationType"""
    defaultValue = 0


_OspfIfAuthType_Type.__name__ = "OspfAuthenticationType"
_OspfIfAuthType_Object = MibTableColumn
ospfIfAuthType = _OspfIfAuthType_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 20),
    _OspfIfAuthType_Type()
)
ospfIfAuthType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfAuthType.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfAuthType.setReference("OSPF Version 2, Appendix D Authentication")
if mibBuilder.loadTexts:
    ospfIfAuthType.setDescription("The authentication type specified for an interface. Note that this object can be used to engage in significant attacks against an OSPF router.")
_OspfIfLsaCount_Type = Gauge32
_OspfIfLsaCount_Object = MibTableColumn
ospfIfLsaCount = _OspfIfLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 21),
    _OspfIfLsaCount_Type()
)
ospfIfLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfLsaCount.setDescription("The total number of link-local link state advertisements in this interface's link-local link state database.")
_OspfIfLsaCksumSum_Type = Unsigned32
_OspfIfLsaCksumSum_Object = MibTableColumn
ospfIfLsaCksumSum = _OspfIfLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 22),
    _OspfIfLsaCksumSum_Type()
)
ospfIfLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfLsaCksumSum.setDescription("The 32-bit unsigned sum of the Link State Advertisements' LS checksums contained in this interface's link-local link state database. The sum can be used to determine if there has been a change in the interface's link state database and to compare the interface link state database of routers attached to the same subnet.")
_OspfIfDesignatedRouterId_Type = RouterID
_OspfIfDesignatedRouterId_Object = MibTableColumn
ospfIfDesignatedRouterId = _OspfIfDesignatedRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 23),
    _OspfIfDesignatedRouterId_Type()
)
ospfIfDesignatedRouterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfDesignatedRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfDesignatedRouterId.setDescription("The Router ID of the designated router.")
_OspfIfBackupDesignatedRouterId_Type = RouterID
_OspfIfBackupDesignatedRouterId_Object = MibTableColumn
ospfIfBackupDesignatedRouterId = _OspfIfBackupDesignatedRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 7, 1, 24),
    _OspfIfBackupDesignatedRouterId_Type()
)
ospfIfBackupDesignatedRouterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfBackupDesignatedRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfBackupDesignatedRouterId.setDescription("The Router ID of the backup designated router.")
_OspfIfMetricTable_Object = MibTable
ospfIfMetricTable = _OspfIfMetricTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 8)
)
if mibBuilder.loadTexts:
    ospfIfMetricTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricTable.setReference("OSPF Version 2, Appendix C.3 Router interface parameters")
if mibBuilder.loadTexts:
    ospfIfMetricTable.setDescription("The Metric Table describes the metrics to be advertised for a specified interface at the various types of service. As such, this table is an adjunct of the OSPF Interface Table. Types of service, as defined by RFC 791, have the ability to request low delay, high bandwidth, or reliable linkage. For the purposes of this specification, the measure of bandwidth: Metric = referenceBandwidth / ifSpeed is the default value. The default reference bandwidth is 10^8. For multiple link interfaces, note that ifSpeed is the sum of the individual link speeds. This yields a number having the following typical values: Network Type/bit rate Metric >= 100 MBPS 1 Ethernet/802.3 10 E1 48 T1 (ESF) 65 64 KBPS 1562 56 KBPS 1785 19.2 KBPS 5208 9.6 KBPS 10416 Routes that are not specified use the default (TOS 0) metric. Note that the default reference bandwidth can be configured using the general group object ospfReferenceBandwidth.")
_OspfIfMetricEntry_Object = MibTableRow
ospfIfMetricEntry = _OspfIfMetricEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 8, 1)
)
ospfIfMetricEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfIfMetricIpAddress"),
    (0, "OSPF-MIB", "ospfIfMetricAddressLessIf"),
    (0, "OSPF-MIB", "ospfIfMetricTOS"),
)
if mibBuilder.loadTexts:
    ospfIfMetricEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricEntry.setReference("OSPF Version 2, Appendix C.3 Router interface parameters")
if mibBuilder.loadTexts:
    ospfIfMetricEntry.setDescription("A particular TOS metric for a non-virtual interface identified by the interface index. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfIfMetricIpAddress_Type = IpAddress
_OspfIfMetricIpAddress_Object = MibTableColumn
ospfIfMetricIpAddress = _OspfIfMetricIpAddress_Object(
    (1, 3, 6, 1, 2, 1, 14, 8, 1, 1),
    _OspfIfMetricIpAddress_Type()
)
ospfIfMetricIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfMetricIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricIpAddress.setDescription("The IP address of this OSPF interface. On row creation, this can be derived from the instance.")
_OspfIfMetricAddressLessIf_Type = InterfaceIndexOrZero
_OspfIfMetricAddressLessIf_Object = MibTableColumn
ospfIfMetricAddressLessIf = _OspfIfMetricAddressLessIf_Object(
    (1, 3, 6, 1, 2, 1, 14, 8, 1, 2),
    _OspfIfMetricAddressLessIf_Type()
)
ospfIfMetricAddressLessIf.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfMetricAddressLessIf.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricAddressLessIf.setDescription("For the purpose of easing the instancing of addressed and addressless interfaces; this variable takes the value 0 on interfaces with IP addresses and the value of ifIndex for interfaces having no IP address. On row creation, this can be derived from the instance.")
_OspfIfMetricTOS_Type = TOSType
_OspfIfMetricTOS_Object = MibTableColumn
ospfIfMetricTOS = _OspfIfMetricTOS_Object(
    (1, 3, 6, 1, 2, 1, 14, 8, 1, 3),
    _OspfIfMetricTOS_Type()
)
ospfIfMetricTOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfIfMetricTOS.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricTOS.setDescription("The Type of Service metric being referenced. On row creation, this can be derived from the instance.")
_OspfIfMetricValue_Type = Metric
_OspfIfMetricValue_Object = MibTableColumn
ospfIfMetricValue = _OspfIfMetricValue_Object(
    (1, 3, 6, 1, 2, 1, 14, 8, 1, 4),
    _OspfIfMetricValue_Type()
)
ospfIfMetricValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfMetricValue.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricValue.setDescription("The metric of using this Type of Service on this interface. The default value of the TOS 0 metric is 10^8 / ifSpeed.")
_OspfIfMetricStatus_Type = RowStatus
_OspfIfMetricStatus_Object = MibTableColumn
ospfIfMetricStatus = _OspfIfMetricStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 8, 1, 5),
    _OspfIfMetricStatus_Type()
)
ospfIfMetricStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfIfMetricStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")
_OspfVirtIfTable_Object = MibTable
ospfVirtIfTable = _OspfVirtIfTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 9)
)
if mibBuilder.loadTexts:
    ospfVirtIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfTable.setReference("OSPF Version 2, Appendix C.4 Virtual link parameters")
if mibBuilder.loadTexts:
    ospfVirtIfTable.setDescription("Information about this router's virtual interfaces that the OSPF Process is configured to carry on.")
_OspfVirtIfEntry_Object = MibTableRow
ospfVirtIfEntry = _OspfVirtIfEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1)
)
ospfVirtIfEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfVirtIfAreaId"),
    (0, "OSPF-MIB", "ospfVirtIfNeighbor"),
)
if mibBuilder.loadTexts:
    ospfVirtIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfEntry.setDescription("Information about a single virtual interface. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfVirtIfAreaId_Type = AreaID
_OspfVirtIfAreaId_Object = MibTableColumn
ospfVirtIfAreaId = _OspfVirtIfAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 1),
    _OspfVirtIfAreaId_Type()
)
ospfVirtIfAreaId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtIfAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfAreaId.setDescription("The transit area that the virtual link traverses. By definition, this is not 0.0.0.0.")
_OspfVirtIfNeighbor_Type = RouterID
_OspfVirtIfNeighbor_Object = MibTableColumn
ospfVirtIfNeighbor = _OspfVirtIfNeighbor_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 2),
    _OspfVirtIfNeighbor_Type()
)
ospfVirtIfNeighbor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtIfNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfNeighbor.setDescription("The Router ID of the virtual neighbor.")


class _OspfVirtIfTransitDelay_Type(UpToMaxAge):
    """Custom type ospfVirtIfTransitDelay based on UpToMaxAge"""
    defaultValue = 1


_OspfVirtIfTransitDelay_Type.__name__ = "UpToMaxAge"
_OspfVirtIfTransitDelay_Object = MibTableColumn
ospfVirtIfTransitDelay = _OspfVirtIfTransitDelay_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 3),
    _OspfVirtIfTransitDelay_Type()
)
ospfVirtIfTransitDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfTransitDelay.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfTransitDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfVirtIfTransitDelay.setDescription("The estimated number of seconds it takes to transmit a Link State update packet over this interface. Note that the minimal value SHOULD be 1 second.")


class _OspfVirtIfRetransInterval_Type(UpToMaxAge):
    """Custom type ospfVirtIfRetransInterval based on UpToMaxAge"""
    defaultValue = 5


_OspfVirtIfRetransInterval_Type.__name__ = "UpToMaxAge"
_OspfVirtIfRetransInterval_Object = MibTableColumn
ospfVirtIfRetransInterval = _OspfVirtIfRetransInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 4),
    _OspfVirtIfRetransInterval_Type()
)
ospfVirtIfRetransInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfRetransInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfRetransInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfVirtIfRetransInterval.setDescription("The number of seconds between link state avertisement retransmissions, for adjacencies belonging to this interface. This value is also used when retransmitting database description and Link State request packets. This value should be well over the expected round-trip time. Note that the minimal value SHOULD be 1 second.")


class _OspfVirtIfHelloInterval_Type(HelloRange):
    """Custom type ospfVirtIfHelloInterval based on HelloRange"""
    defaultValue = 10


_OspfVirtIfHelloInterval_Type.__name__ = "HelloRange"
_OspfVirtIfHelloInterval_Object = MibTableColumn
ospfVirtIfHelloInterval = _OspfVirtIfHelloInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 5),
    _OspfVirtIfHelloInterval_Type()
)
ospfVirtIfHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfVirtIfHelloInterval.setDescription("The length of time, in seconds, between the Hello packets that the router sends on the interface. This value must be the same for the virtual neighbor.")


class _OspfVirtIfRtrDeadInterval_Type(PositiveInteger):
    """Custom type ospfVirtIfRtrDeadInterval based on PositiveInteger"""
    defaultValue = 60


_OspfVirtIfRtrDeadInterval_Type.__name__ = "PositiveInteger"
_OspfVirtIfRtrDeadInterval_Object = MibTableColumn
ospfVirtIfRtrDeadInterval = _OspfVirtIfRtrDeadInterval_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 6),
    _OspfVirtIfRtrDeadInterval_Type()
)
ospfVirtIfRtrDeadInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfRtrDeadInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfRtrDeadInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfVirtIfRtrDeadInterval.setDescription("The number of seconds that a router's Hello packets have not been seen before its neighbors declare the router down. This should be some multiple of the Hello interval. This value must be the same for the virtual neighbor.")


class _OspfVirtIfState_Type(Integer32):
    """Custom type ospfVirtIfState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("pointToPoint", 4))
    )


_OspfVirtIfState_Type.__name__ = "Integer32"
_OspfVirtIfState_Object = MibTableColumn
ospfVirtIfState = _OspfVirtIfState_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 7),
    _OspfVirtIfState_Type()
)
ospfVirtIfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtIfState.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfState.setDescription("OSPF virtual interface states.")
_OspfVirtIfEvents_Type = Counter32
_OspfVirtIfEvents_Object = MibTableColumn
ospfVirtIfEvents = _OspfVirtIfEvents_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 8),
    _OspfVirtIfEvents_Type()
)
ospfVirtIfEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtIfEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfEvents.setDescription("The number of state changes or error events on this virtual link. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")


class _OspfVirtIfAuthKey_Type(OctetString):
    """Custom type ospfVirtIfAuthKey based on OctetString"""
    defaultHexValue = "0000000000000000"

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 256),
    )


_OspfVirtIfAuthKey_Type.__name__ = "OctetString"
_OspfVirtIfAuthKey_Object = MibTableColumn
ospfVirtIfAuthKey = _OspfVirtIfAuthKey_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 9),
    _OspfVirtIfAuthKey_Type()
)
ospfVirtIfAuthKey.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfAuthKey.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfAuthKey.setReference("OSPF Version 2, Section 9 The Interface Data Structure")
if mibBuilder.loadTexts:
    ospfVirtIfAuthKey.setDescription("The cleartext password used as an OSPF authentication key when simplePassword security is enabled. This object does not access any OSPF cryptogaphic (e.g., MD5) authentication key under any circumstance. If the key length is shorter than 8 octets, the agent will left adjust and zero fill to 8 octets. Unauthenticated interfaces need no authentication key, and simple password authentication cannot use a key of more than 8 octets. Note that the use of simplePassword authentication is NOT recommended when there is concern regarding attack upon the OSPF system. SimplePassword authentication is only sufficient to protect against accidental misconfigurations because it re-uses cleartext passwords. [RFC1704] When read, ospfIfAuthKey always returns an octet string of length zero.")
_OspfVirtIfStatus_Type = RowStatus
_OspfVirtIfStatus_Object = MibTableColumn
ospfVirtIfStatus = _OspfVirtIfStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 10),
    _OspfVirtIfStatus_Type()
)
ospfVirtIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfVirtIfAuthType_Type(OspfAuthenticationType):
    """Custom type ospfVirtIfAuthType based on OspfAuthenticationType"""
    defaultValue = 0


_OspfVirtIfAuthType_Type.__name__ = "OspfAuthenticationType"
_OspfVirtIfAuthType_Object = MibTableColumn
ospfVirtIfAuthType = _OspfVirtIfAuthType_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 11),
    _OspfVirtIfAuthType_Type()
)
ospfVirtIfAuthType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfVirtIfAuthType.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfAuthType.setReference("OSPF Version 2, Appendix E Authentication")
if mibBuilder.loadTexts:
    ospfVirtIfAuthType.setDescription("The authentication type specified for a virtual interface. Note that this object can be used to engage in significant attacks against an OSPF router.")
_OspfVirtIfLsaCount_Type = Gauge32
_OspfVirtIfLsaCount_Object = MibTableColumn
ospfVirtIfLsaCount = _OspfVirtIfLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 12),
    _OspfVirtIfLsaCount_Type()
)
ospfVirtIfLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtIfLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfLsaCount.setDescription("The total number of link-local link state advertisements in this virtual interface's link-local link state database.")
_OspfVirtIfLsaCksumSum_Type = Unsigned32
_OspfVirtIfLsaCksumSum_Object = MibTableColumn
ospfVirtIfLsaCksumSum = _OspfVirtIfLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 14, 9, 1, 13),
    _OspfVirtIfLsaCksumSum_Type()
)
ospfVirtIfLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtIfLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfLsaCksumSum.setDescription("The 32-bit unsigned sum of the link state advertisements' LS checksums contained in this virtual interface's link-local link state database. The sum can be used to determine if there has been a change in the virtual interface's link state database, and to compare the virtual interface link state database of the virtual neighbors.")
_OspfNbrTable_Object = MibTable
ospfNbrTable = _OspfNbrTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 10)
)
if mibBuilder.loadTexts:
    ospfNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrTable.setReference("OSPF Version 2, Section 10 The Neighbor Data Structure")
if mibBuilder.loadTexts:
    ospfNbrTable.setDescription("A table describing all non-virtual neighbors in the locality of the OSPF router.")
_OspfNbrEntry_Object = MibTableRow
ospfNbrEntry = _OspfNbrEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1)
)
ospfNbrEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfNbrIpAddr"),
    (0, "OSPF-MIB", "ospfNbrAddressLessIndex"),
)
if mibBuilder.loadTexts:
    ospfNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrEntry.setReference("OSPF Version 2, Section 10 The Neighbor Data Structure")
if mibBuilder.loadTexts:
    ospfNbrEntry.setDescription("The information regarding a single neighbor. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfNbrIpAddr_Type = IpAddress
_OspfNbrIpAddr_Object = MibTableColumn
ospfNbrIpAddr = _OspfNbrIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 1),
    _OspfNbrIpAddr_Type()
)
ospfNbrIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrIpAddr.setDescription("The IP address this neighbor is using in its IP source address. Note that, on addressless links, this will not be 0.0.0.0 but the address of another of the neighbor's interfaces.")
_OspfNbrAddressLessIndex_Type = InterfaceIndexOrZero
_OspfNbrAddressLessIndex_Object = MibTableColumn
ospfNbrAddressLessIndex = _OspfNbrAddressLessIndex_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 2),
    _OspfNbrAddressLessIndex_Type()
)
ospfNbrAddressLessIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrAddressLessIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrAddressLessIndex.setDescription("On an interface having an IP address, zero. On addressless interfaces, the corresponding value of ifIndex in the Internet Standard MIB. On row creation, this can be derived from the instance.")


class _OspfNbrRtrId_Type(RouterID):
    """Custom type ospfNbrRtrId based on RouterID"""
    defaultHexValue = "00000000"


_OspfNbrRtrId_Type.__name__ = "RouterID"
_OspfNbrRtrId_Object = MibTableColumn
ospfNbrRtrId = _OspfNbrRtrId_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 3),
    _OspfNbrRtrId_Type()
)
ospfNbrRtrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrRtrId.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrRtrId.setDescription("A 32-bit integer (represented as a type IpAddress) uniquely identifying the neighboring router in the Autonomous System.")


class _OspfNbrOptions_Type(Integer32):
    """Custom type ospfNbrOptions based on Integer32"""
    defaultValue = 0


_OspfNbrOptions_Type.__name__ = "Integer32"
_OspfNbrOptions_Object = MibTableColumn
ospfNbrOptions = _OspfNbrOptions_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 4),
    _OspfNbrOptions_Type()
)
ospfNbrOptions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrOptions.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrOptions.setReference("OSPF Version 2, Section 12.1.2 Options")
if mibBuilder.loadTexts:
    ospfNbrOptions.setDescription("A bit mask corresponding to the neighbor's options field. Bit 0, if set, indicates that the system will operate on Type of Service metrics other than TOS 0. If zero, the neighbor will ignore all metrics except the TOS 0 metric. Bit 1, if set, indicates that the associated area accepts and operates on external information; if zero, it is a stub area. Bit 2, if set, indicates that the system is capable of routing IP multicast datagrams, that is that it implements the multicast extensions to OSPF. Bit 3, if set, indicates that the associated area is an NSSA. These areas are capable of carrying type-7 external advertisements, which are translated into type-5 external advertisements at NSSA borders.")


class _OspfNbrPriority_Type(DesignatedRouterPriority):
    """Custom type ospfNbrPriority based on DesignatedRouterPriority"""
    defaultValue = 1


_OspfNbrPriority_Type.__name__ = "DesignatedRouterPriority"
_OspfNbrPriority_Object = MibTableColumn
ospfNbrPriority = _OspfNbrPriority_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 5),
    _OspfNbrPriority_Type()
)
ospfNbrPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfNbrPriority.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrPriority.setDescription("The priority of this neighbor in the designated router election algorithm. The value 0 signifies that the neighbor is not eligible to become the designated router on this particular network.")


class _OspfNbrState_Type(Integer32):
    """Custom type ospfNbrState based on Integer32"""
    defaultValue = 1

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
        *(("down", 1),
          ("attempt", 2),
          ("init", 3),
          ("twoWay", 4),
          ("exchangeStart", 5),
          ("exchange", 6),
          ("loading", 7),
          ("full", 8))
    )


_OspfNbrState_Type.__name__ = "Integer32"
_OspfNbrState_Object = MibTableColumn
ospfNbrState = _OspfNbrState_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 6),
    _OspfNbrState_Type()
)
ospfNbrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrState.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrState.setReference("OSPF Version 2, Section 10.1 Neighbor States")
if mibBuilder.loadTexts:
    ospfNbrState.setDescription("The state of the relationship with this neighbor.")
_OspfNbrEvents_Type = Counter32
_OspfNbrEvents_Object = MibTableColumn
ospfNbrEvents = _OspfNbrEvents_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 7),
    _OspfNbrEvents_Type()
)
ospfNbrEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrEvents.setDescription("The number of times this neighbor relationship has changed state or an error has occurred. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")
_OspfNbrLsRetransQLen_Type = Gauge32
_OspfNbrLsRetransQLen_Object = MibTableColumn
ospfNbrLsRetransQLen = _OspfNbrLsRetransQLen_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 8),
    _OspfNbrLsRetransQLen_Type()
)
ospfNbrLsRetransQLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrLsRetransQLen.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrLsRetransQLen.setDescription("The current length of the retransmission queue.")
_OspfNbmaNbrStatus_Type = RowStatus
_OspfNbmaNbrStatus_Object = MibTableColumn
ospfNbmaNbrStatus = _OspfNbmaNbrStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 9),
    _OspfNbmaNbrStatus_Type()
)
ospfNbmaNbrStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfNbmaNbrStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbmaNbrStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfNbmaNbrPermanence_Type(Integer32):
    """Custom type ospfNbmaNbrPermanence based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("dynamic", 1),
          ("permanent", 2))
    )


_OspfNbmaNbrPermanence_Type.__name__ = "Integer32"
_OspfNbmaNbrPermanence_Object = MibTableColumn
ospfNbmaNbrPermanence = _OspfNbmaNbrPermanence_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 10),
    _OspfNbmaNbrPermanence_Type()
)
ospfNbmaNbrPermanence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbmaNbrPermanence.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbmaNbrPermanence.setDescription("This variable displays the status of the entry; 'dynamic' and 'permanent' refer to how the neighbor became known.")
_OspfNbrHelloSuppressed_Type = TruthValue
_OspfNbrHelloSuppressed_Object = MibTableColumn
ospfNbrHelloSuppressed = _OspfNbrHelloSuppressed_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 11),
    _OspfNbrHelloSuppressed_Type()
)
ospfNbrHelloSuppressed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrHelloSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrHelloSuppressed.setDescription("Indicates whether Hellos are being suppressed to the neighbor.")


class _OspfNbrRestartHelperStatus_Type(Integer32):
    """Custom type ospfNbrRestartHelperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notHelping", 1),
          ("helping", 2))
    )


_OspfNbrRestartHelperStatus_Type.__name__ = "Integer32"
_OspfNbrRestartHelperStatus_Object = MibTableColumn
ospfNbrRestartHelperStatus = _OspfNbrRestartHelperStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 12),
    _OspfNbrRestartHelperStatus_Type()
)
ospfNbrRestartHelperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperStatus.setDescription("Indicates whether the router is acting as a graceful restart helper for the neighbor.")
_OspfNbrRestartHelperAge_Type = Unsigned32
_OspfNbrRestartHelperAge_Object = MibTableColumn
ospfNbrRestartHelperAge = _OspfNbrRestartHelperAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 13),
    _OspfNbrRestartHelperAge_Type()
)
ospfNbrRestartHelperAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperAge.setDescription("Remaining time in current OSPF graceful restart interval, if the router is acting as a restart helper for the neighbor.")


class _OspfNbrRestartHelperExitReason_Type(Integer32):
    """Custom type ospfNbrRestartHelperExitReason based on Integer32"""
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
        *(("none", 1),
          ("inProgress", 2),
          ("completed", 3),
          ("timedOut", 4),
          ("topologyChanged", 5))
    )


_OspfNbrRestartHelperExitReason_Type.__name__ = "Integer32"
_OspfNbrRestartHelperExitReason_Object = MibTableColumn
ospfNbrRestartHelperExitReason = _OspfNbrRestartHelperExitReason_Object(
    (1, 3, 6, 1, 2, 1, 14, 10, 1, 14),
    _OspfNbrRestartHelperExitReason_Type()
)
ospfNbrRestartHelperExitReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperExitReason.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrRestartHelperExitReason.setDescription("Describes the outcome of the last attempt at acting as a graceful restart helper for the neighbor.")
_OspfVirtNbrTable_Object = MibTable
ospfVirtNbrTable = _OspfVirtNbrTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 11)
)
if mibBuilder.loadTexts:
    ospfVirtNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrTable.setReference("OSPF Version 2, Section 15 Virtual Links")
if mibBuilder.loadTexts:
    ospfVirtNbrTable.setDescription("This table describes all virtual neighbors. Since virtual links are configured in the Virtual Interface Table, this table is read-only.")
_OspfVirtNbrEntry_Object = MibTableRow
ospfVirtNbrEntry = _OspfVirtNbrEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1)
)
ospfVirtNbrEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfVirtNbrArea"),
    (0, "OSPF-MIB", "ospfVirtNbrRtrId"),
)
if mibBuilder.loadTexts:
    ospfVirtNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrEntry.setDescription("Virtual neighbor information.")
_OspfVirtNbrArea_Type = AreaID
_OspfVirtNbrArea_Object = MibTableColumn
ospfVirtNbrArea = _OspfVirtNbrArea_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 1),
    _OspfVirtNbrArea_Type()
)
ospfVirtNbrArea.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrArea.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrArea.setDescription("The Transit Area Identifier.")
_OspfVirtNbrRtrId_Type = RouterID
_OspfVirtNbrRtrId_Object = MibTableColumn
ospfVirtNbrRtrId = _OspfVirtNbrRtrId_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 2),
    _OspfVirtNbrRtrId_Type()
)
ospfVirtNbrRtrId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrRtrId.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrRtrId.setDescription("A 32-bit integer uniquely identifying the neighboring router in the Autonomous System.")
_OspfVirtNbrIpAddr_Type = IpAddress
_OspfVirtNbrIpAddr_Object = MibTableColumn
ospfVirtNbrIpAddr = _OspfVirtNbrIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 3),
    _OspfVirtNbrIpAddr_Type()
)
ospfVirtNbrIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrIpAddr.setDescription("The IP address this virtual neighbor is using.")
_OspfVirtNbrOptions_Type = Integer32
_OspfVirtNbrOptions_Object = MibTableColumn
ospfVirtNbrOptions = _OspfVirtNbrOptions_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 4),
    _OspfVirtNbrOptions_Type()
)
ospfVirtNbrOptions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrOptions.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrOptions.setDescription("A bit mask corresponding to the neighbor's options field. Bit 1, if set, indicates that the system will operate on Type of Service metrics other than TOS 0. If zero, the neighbor will ignore all metrics except the TOS 0 metric. Bit 2, if set, indicates that the system is network multicast capable, i.e., that it implements OSPF multicast routing.")


class _OspfVirtNbrState_Type(Integer32):
    """Custom type ospfVirtNbrState based on Integer32"""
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
        *(("down", 1),
          ("attempt", 2),
          ("init", 3),
          ("twoWay", 4),
          ("exchangeStart", 5),
          ("exchange", 6),
          ("loading", 7),
          ("full", 8))
    )


_OspfVirtNbrState_Type.__name__ = "Integer32"
_OspfVirtNbrState_Object = MibTableColumn
ospfVirtNbrState = _OspfVirtNbrState_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 5),
    _OspfVirtNbrState_Type()
)
ospfVirtNbrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrState.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrState.setDescription("The state of the virtual neighbor relationship.")
_OspfVirtNbrEvents_Type = Counter32
_OspfVirtNbrEvents_Object = MibTableColumn
ospfVirtNbrEvents = _OspfVirtNbrEvents_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 6),
    _OspfVirtNbrEvents_Type()
)
ospfVirtNbrEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrEvents.setDescription("The number of times this virtual link has changed its state or an error has occurred. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of ospfDiscontinuityTime.")
_OspfVirtNbrLsRetransQLen_Type = Gauge32
_OspfVirtNbrLsRetransQLen_Object = MibTableColumn
ospfVirtNbrLsRetransQLen = _OspfVirtNbrLsRetransQLen_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 7),
    _OspfVirtNbrLsRetransQLen_Type()
)
ospfVirtNbrLsRetransQLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrLsRetransQLen.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrLsRetransQLen.setDescription("The current length of the retransmission queue.")
_OspfVirtNbrHelloSuppressed_Type = TruthValue
_OspfVirtNbrHelloSuppressed_Object = MibTableColumn
ospfVirtNbrHelloSuppressed = _OspfVirtNbrHelloSuppressed_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 8),
    _OspfVirtNbrHelloSuppressed_Type()
)
ospfVirtNbrHelloSuppressed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrHelloSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrHelloSuppressed.setDescription("Indicates whether Hellos are being suppressed to the neighbor.")


class _OspfVirtNbrRestartHelperStatus_Type(Integer32):
    """Custom type ospfVirtNbrRestartHelperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("notHelping", 1),
          ("helping", 2))
    )


_OspfVirtNbrRestartHelperStatus_Type.__name__ = "Integer32"
_OspfVirtNbrRestartHelperStatus_Object = MibTableColumn
ospfVirtNbrRestartHelperStatus = _OspfVirtNbrRestartHelperStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 9),
    _OspfVirtNbrRestartHelperStatus_Type()
)
ospfVirtNbrRestartHelperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperStatus.setDescription("Indicates whether the router is acting as a graceful restart helper for the neighbor.")
_OspfVirtNbrRestartHelperAge_Type = Unsigned32
_OspfVirtNbrRestartHelperAge_Object = MibTableColumn
ospfVirtNbrRestartHelperAge = _OspfVirtNbrRestartHelperAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 10),
    _OspfVirtNbrRestartHelperAge_Type()
)
ospfVirtNbrRestartHelperAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperAge.setDescription("Remaining time in current OSPF graceful restart interval, if the router is acting as a restart helper for the neighbor.")


class _OspfVirtNbrRestartHelperExitReason_Type(Integer32):
    """Custom type ospfVirtNbrRestartHelperExitReason based on Integer32"""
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
        *(("none", 1),
          ("inProgress", 2),
          ("completed", 3),
          ("timedOut", 4),
          ("topologyChanged", 5))
    )


_OspfVirtNbrRestartHelperExitReason_Type.__name__ = "Integer32"
_OspfVirtNbrRestartHelperExitReason_Object = MibTableColumn
ospfVirtNbrRestartHelperExitReason = _OspfVirtNbrRestartHelperExitReason_Object(
    (1, 3, 6, 1, 2, 1, 14, 11, 1, 11),
    _OspfVirtNbrRestartHelperExitReason_Type()
)
ospfVirtNbrRestartHelperExitReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperExitReason.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrRestartHelperExitReason.setDescription("Describes the outcome of the last attempt at acting as a graceful restart helper for the neighbor.")
_OspfExtLsdbTable_Object = MibTable
ospfExtLsdbTable = _OspfExtLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 12)
)
if mibBuilder.loadTexts:
    ospfExtLsdbTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbTable.setReference("OSPF Version 2, Section 12 Link State Advertisements")
if mibBuilder.loadTexts:
    ospfExtLsdbTable.setDescription("The OSPF Process's external LSA link state database. This table is identical to the OSPF LSDB Table in format, but contains only external link state advertisements. The purpose is to allow external LSAs to be displayed once for the router rather than once in each non-stub area. Note that external LSAs are also in the AS-scope link state database.")
_OspfExtLsdbEntry_Object = MibTableRow
ospfExtLsdbEntry = _OspfExtLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1)
)
ospfExtLsdbEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfExtLsdbType"),
    (0, "OSPF-MIB", "ospfExtLsdbLsid"),
    (0, "OSPF-MIB", "ospfExtLsdbRouterId"),
)
if mibBuilder.loadTexts:
    ospfExtLsdbEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbEntry.setDescription("A single link state advertisement.")


class _OspfExtLsdbType_Type(Integer32):
    """Custom type ospfExtLsdbType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            5
        )
    )
    namedValues = NamedValues(
        ("asExternalLink", 5)
    )


_OspfExtLsdbType_Type.__name__ = "Integer32"
_OspfExtLsdbType_Object = MibTableColumn
ospfExtLsdbType = _OspfExtLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 1),
    _OspfExtLsdbType_Type()
)
ospfExtLsdbType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbType.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbType.setReference("OSPF Version 2, Appendix A.4.1 The Link State Advertisement header")
if mibBuilder.loadTexts:
    ospfExtLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format.")
_OspfExtLsdbLsid_Type = IpAddress
_OspfExtLsdbLsid_Object = MibTableColumn
ospfExtLsdbLsid = _OspfExtLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 2),
    _OspfExtLsdbLsid_Type()
)
ospfExtLsdbLsid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbLsid.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbLsid.setReference("OSPF Version 2, Section 12.1.4 Link State ID")
if mibBuilder.loadTexts:
    ospfExtLsdbLsid.setDescription("The Link State ID is an LS Type Specific field containing either a Router ID or an IP address; it identifies the piece of the routing domain that is being described by the advertisement.")
_OspfExtLsdbRouterId_Type = RouterID
_OspfExtLsdbRouterId_Object = MibTableColumn
ospfExtLsdbRouterId = _OspfExtLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 3),
    _OspfExtLsdbRouterId_Type()
)
ospfExtLsdbRouterId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbRouterId.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbRouterId.setReference("OSPF Version 2, Appendix C.1 Global parameters")
if mibBuilder.loadTexts:
    ospfExtLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_OspfExtLsdbSequence_Type = Integer32
_OspfExtLsdbSequence_Object = MibTableColumn
ospfExtLsdbSequence = _OspfExtLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 4),
    _OspfExtLsdbSequence_Type()
)
ospfExtLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbSequence.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbSequence.setReference("OSPF Version 2, Section 12.1.6 LS sequence number")
if mibBuilder.loadTexts:
    ospfExtLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It starts with the value '80000001'h, or -'7FFFFFFF'h, and increments until '7FFFFFFF'h. Thus, a typical sequence number will be very negative. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_OspfExtLsdbAge_Type = Integer32
_OspfExtLsdbAge_Object = MibTableColumn
ospfExtLsdbAge = _OspfExtLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 5),
    _OspfExtLsdbAge_Type()
)
ospfExtLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbAge.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfExtLsdbAge.setReference("OSPF Version 2, Section 12.1.1 LS age")
if mibBuilder.loadTexts:
    ospfExtLsdbAge.setDescription("This field is the age of the link state advertisement in seconds.")
_OspfExtLsdbChecksum_Type = Integer32
_OspfExtLsdbChecksum_Object = MibTableColumn
ospfExtLsdbChecksum = _OspfExtLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 6),
    _OspfExtLsdbChecksum_Type()
)
ospfExtLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbChecksum.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7 LS checksum")
if mibBuilder.loadTexts:
    ospfExtLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _OspfExtLsdbAdvertisement_Type(OctetString):
    """Custom type ospfExtLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(36, 36),
    )
    fixed_length = 36


_OspfExtLsdbAdvertisement_Type.__name__ = "OctetString"
_OspfExtLsdbAdvertisement_Object = MibTableColumn
ospfExtLsdbAdvertisement = _OspfExtLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 14, 12, 1, 7),
    _OspfExtLsdbAdvertisement_Type()
)
ospfExtLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfExtLsdbAdvertisement.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbAdvertisement.setReference("OSPF Version 2, Section 12 Link State Advertisements")
if mibBuilder.loadTexts:
    ospfExtLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_OspfRouteGroup_ObjectIdentity = ObjectIdentity
ospfRouteGroup = _OspfRouteGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 13)
)
_OspfIntraArea_ObjectIdentity = ObjectIdentity
ospfIntraArea = _OspfIntraArea_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 13, 1)
)
_OspfInterArea_ObjectIdentity = ObjectIdentity
ospfInterArea = _OspfInterArea_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 13, 2)
)
_OspfExternalType1_ObjectIdentity = ObjectIdentity
ospfExternalType1 = _OspfExternalType1_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 13, 3)
)
_OspfExternalType2_ObjectIdentity = ObjectIdentity
ospfExternalType2 = _OspfExternalType2_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 13, 4)
)
_OspfAreaAggregateTable_Object = MibTable
ospfAreaAggregateTable = _OspfAreaAggregateTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 14)
)
if mibBuilder.loadTexts:
    ospfAreaAggregateTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateTable.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaAggregateTable.setDescription("The Area Aggregate Table acts as an adjunct to the Area Table. It describes those address aggregates that are configured to be propagated from an area. Its purpose is to reduce the amount of information that is known beyond an Area's borders. It contains a set of IP address ranges specified by an IP address/IP network mask pair. For example, a class B address range of X.X.X.X with a network mask of 255.255.0.0 includes all IP addresses from X.X.0.0 to X.X.255.255. Note that if ranges are configured such that one range subsumes another range (e.g., 10.0.0.0 mask 255.0.0.0 and 10.1.0.0 mask 255.255.0.0), the most specific match is the preferred one.")
_OspfAreaAggregateEntry_Object = MibTableRow
ospfAreaAggregateEntry = _OspfAreaAggregateEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1)
)
ospfAreaAggregateEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfAreaAggregateAreaID"),
    (0, "OSPF-MIB", "ospfAreaAggregateLsdbType"),
    (0, "OSPF-MIB", "ospfAreaAggregateNet"),
    (0, "OSPF-MIB", "ospfAreaAggregateMask"),
)
if mibBuilder.loadTexts:
    ospfAreaAggregateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateEntry.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaAggregateEntry.setDescription("A single area aggregate entry. Information in this table is persistent and when this object is written the entity SHOULD save the change to non-volatile storage.")
_OspfAreaAggregateAreaID_Type = AreaID
_OspfAreaAggregateAreaID_Object = MibTableColumn
ospfAreaAggregateAreaID = _OspfAreaAggregateAreaID_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 1),
    _OspfAreaAggregateAreaID_Type()
)
ospfAreaAggregateAreaID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaAggregateAreaID.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateAreaID.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaAggregateAreaID.setDescription("The area within which the address aggregate is to be found.")


class _OspfAreaAggregateLsdbType_Type(Integer32):
    """Custom type ospfAreaAggregateLsdbType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(3,
              7)
        )
    )
    namedValues = NamedValues(
        *(("summaryLink", 3),
          ("nssaExternalLink", 7))
    )


_OspfAreaAggregateLsdbType_Type.__name__ = "Integer32"
_OspfAreaAggregateLsdbType_Object = MibTableColumn
ospfAreaAggregateLsdbType = _OspfAreaAggregateLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 2),
    _OspfAreaAggregateLsdbType_Type()
)
ospfAreaAggregateLsdbType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaAggregateLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateLsdbType.setReference("OSPF Version 2, Appendix A.4.1 The Link State Advertisement header")
if mibBuilder.loadTexts:
    ospfAreaAggregateLsdbType.setDescription("The type of the address aggregate. This field specifies the Lsdb type that this address aggregate applies to.")
_OspfAreaAggregateNet_Type = IpAddress
_OspfAreaAggregateNet_Object = MibTableColumn
ospfAreaAggregateNet = _OspfAreaAggregateNet_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 3),
    _OspfAreaAggregateNet_Type()
)
ospfAreaAggregateNet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaAggregateNet.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateNet.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaAggregateNet.setDescription("The IP address of the net or subnet indicated by the range.")
_OspfAreaAggregateMask_Type = IpAddress
_OspfAreaAggregateMask_Object = MibTableColumn
ospfAreaAggregateMask = _OspfAreaAggregateMask_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 4),
    _OspfAreaAggregateMask_Type()
)
ospfAreaAggregateMask.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaAggregateMask.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateMask.setReference("OSPF Version 2, Appendix C.2 Area parameters")
if mibBuilder.loadTexts:
    ospfAreaAggregateMask.setDescription("The subnet mask that pertains to the net or subnet.")
_OspfAreaAggregateStatus_Type = RowStatus
_OspfAreaAggregateStatus_Object = MibTableColumn
ospfAreaAggregateStatus = _OspfAreaAggregateStatus_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 5),
    _OspfAreaAggregateStatus_Type()
)
ospfAreaAggregateStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaAggregateStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _OspfAreaAggregateEffect_Type(Integer32):
    """Custom type ospfAreaAggregateEffect based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("advertiseMatching", 1),
          ("doNotAdvertiseMatching", 2))
    )


_OspfAreaAggregateEffect_Type.__name__ = "Integer32"
_OspfAreaAggregateEffect_Object = MibTableColumn
ospfAreaAggregateEffect = _OspfAreaAggregateEffect_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 6),
    _OspfAreaAggregateEffect_Type()
)
ospfAreaAggregateEffect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaAggregateEffect.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateEffect.setDescription("Subnets subsumed by ranges either trigger the advertisement of the indicated aggregate (advertiseMatching) or result in the subnet's not being advertised at all outside the area.")


class _OspfAreaAggregateExtRouteTag_Type(Unsigned32):
    """Custom type ospfAreaAggregateExtRouteTag based on Unsigned32"""
    defaultValue = 0


_OspfAreaAggregateExtRouteTag_Type.__name__ = "Unsigned32"
_OspfAreaAggregateExtRouteTag_Object = MibTableColumn
ospfAreaAggregateExtRouteTag = _OspfAreaAggregateExtRouteTag_Object(
    (1, 3, 6, 1, 2, 1, 14, 14, 1, 7),
    _OspfAreaAggregateExtRouteTag_Type()
)
ospfAreaAggregateExtRouteTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfAreaAggregateExtRouteTag.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateExtRouteTag.setDescription("External route tag to be included in NSSA (type-7) LSAs.")
_OspfConformance_ObjectIdentity = ObjectIdentity
ospfConformance = _OspfConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 15)
)
_OspfGroups_ObjectIdentity = ObjectIdentity
ospfGroups = _OspfGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 15, 1)
)
_OspfCompliances_ObjectIdentity = ObjectIdentity
ospfCompliances = _OspfCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 14, 15, 2)
)
_OspfLocalLsdbTable_Object = MibTable
ospfLocalLsdbTable = _OspfLocalLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 17)
)
if mibBuilder.loadTexts:
    ospfLocalLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbTable.setReference("OSPF Version 2, Section 12 Link State Advertisements and The OSPF Opaque LSA Option")
if mibBuilder.loadTexts:
    ospfLocalLsdbTable.setDescription("The OSPF Process's link-local link state database for non-virtual links. This table is identical to the OSPF LSDB Table in format, but contains only link-local Link State Advertisements for non-virtual links. The purpose is to allow link-local LSAs to be displayed for each non-virtual interface. This table is implemented to support type-9 LSAs that are defined in 'The OSPF Opaque LSA Option'.")
_OspfLocalLsdbEntry_Object = MibTableRow
ospfLocalLsdbEntry = _OspfLocalLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1)
)
ospfLocalLsdbEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfLocalLsdbIpAddress"),
    (0, "OSPF-MIB", "ospfLocalLsdbAddressLessIf"),
    (0, "OSPF-MIB", "ospfLocalLsdbType"),
    (0, "OSPF-MIB", "ospfLocalLsdbLsid"),
    (0, "OSPF-MIB", "ospfLocalLsdbRouterId"),
)
if mibBuilder.loadTexts:
    ospfLocalLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbEntry.setDescription("A single link state advertisement.")
_OspfLocalLsdbIpAddress_Type = IpAddress
_OspfLocalLsdbIpAddress_Object = MibTableColumn
ospfLocalLsdbIpAddress = _OspfLocalLsdbIpAddress_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 1),
    _OspfLocalLsdbIpAddress_Type()
)
ospfLocalLsdbIpAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfLocalLsdbIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbIpAddress.setReference("OSPF Version 2, Appendix C.3 Interface parameters")
if mibBuilder.loadTexts:
    ospfLocalLsdbIpAddress.setDescription("The IP address of the interface from which the LSA was received if the interface is numbered.")
_OspfLocalLsdbAddressLessIf_Type = InterfaceIndexOrZero
_OspfLocalLsdbAddressLessIf_Object = MibTableColumn
ospfLocalLsdbAddressLessIf = _OspfLocalLsdbAddressLessIf_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 2),
    _OspfLocalLsdbAddressLessIf_Type()
)
ospfLocalLsdbAddressLessIf.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfLocalLsdbAddressLessIf.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbAddressLessIf.setReference("OSPF Version 2, Appendix C.3 Interface parameters")
if mibBuilder.loadTexts:
    ospfLocalLsdbAddressLessIf.setDescription("The interface index of the interface from which the LSA was received if the interface is unnumbered.")


class _OspfLocalLsdbType_Type(Integer32):
    """Custom type ospfLocalLsdbType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            9
        )
    )
    namedValues = NamedValues(
        ("localOpaqueLink", 9)
    )


_OspfLocalLsdbType_Type.__name__ = "Integer32"
_OspfLocalLsdbType_Object = MibTableColumn
ospfLocalLsdbType = _OspfLocalLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 3),
    _OspfLocalLsdbType_Type()
)
ospfLocalLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfLocalLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbType.setReference("OSPF Version 2, Appendix A.4.1 The Link State Advertisement header")
if mibBuilder.loadTexts:
    ospfLocalLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format.")
_OspfLocalLsdbLsid_Type = IpAddress
_OspfLocalLsdbLsid_Object = MibTableColumn
ospfLocalLsdbLsid = _OspfLocalLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 4),
    _OspfLocalLsdbLsid_Type()
)
ospfLocalLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfLocalLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbLsid.setReference("OSPF Version 2, Section 12.1.4 Link State ID")
if mibBuilder.loadTexts:
    ospfLocalLsdbLsid.setDescription("The Link State ID is an LS Type Specific field containing a 32-bit identifier in IP address format; it identifies the piece of the routing domain that is being described by the advertisement.")
_OspfLocalLsdbRouterId_Type = RouterID
_OspfLocalLsdbRouterId_Object = MibTableColumn
ospfLocalLsdbRouterId = _OspfLocalLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 5),
    _OspfLocalLsdbRouterId_Type()
)
ospfLocalLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfLocalLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbRouterId.setReference("OSPF Version 2, Appendix C.1 Global parameters")
if mibBuilder.loadTexts:
    ospfLocalLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_OspfLocalLsdbSequence_Type = Integer32
_OspfLocalLsdbSequence_Object = MibTableColumn
ospfLocalLsdbSequence = _OspfLocalLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 6),
    _OspfLocalLsdbSequence_Type()
)
ospfLocalLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLocalLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbSequence.setReference("OSPF Version 2, Section 12.1.6 LS sequence number")
if mibBuilder.loadTexts:
    ospfLocalLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It starts with the value '80000001'h, or -'7FFFFFFF'h, and increments until '7FFFFFFF'h. Thus, a typical sequence number will be very negative. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_OspfLocalLsdbAge_Type = Integer32
_OspfLocalLsdbAge_Object = MibTableColumn
ospfLocalLsdbAge = _OspfLocalLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 7),
    _OspfLocalLsdbAge_Type()
)
ospfLocalLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLocalLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfLocalLsdbAge.setReference("OSPF Version 2, Section 12.1.1 LS age")
if mibBuilder.loadTexts:
    ospfLocalLsdbAge.setDescription("This field is the age of the link state advertisement in seconds.")
_OspfLocalLsdbChecksum_Type = Integer32
_OspfLocalLsdbChecksum_Object = MibTableColumn
ospfLocalLsdbChecksum = _OspfLocalLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 8),
    _OspfLocalLsdbChecksum_Type()
)
ospfLocalLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLocalLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7 LS checksum")
if mibBuilder.loadTexts:
    ospfLocalLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _OspfLocalLsdbAdvertisement_Type(OctetString):
    """Custom type ospfLocalLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_OspfLocalLsdbAdvertisement_Type.__name__ = "OctetString"
_OspfLocalLsdbAdvertisement_Object = MibTableColumn
ospfLocalLsdbAdvertisement = _OspfLocalLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 14, 17, 1, 9),
    _OspfLocalLsdbAdvertisement_Type()
)
ospfLocalLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfLocalLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbAdvertisement.setReference("OSPF Version 2, Section 12 Link State Advertisements")
if mibBuilder.loadTexts:
    ospfLocalLsdbAdvertisement.setDescription("The entire link state advertisement, including its header. Note that for variable length LSAs, SNMP agents may not be able to return the largest string size.")
_OspfVirtLocalLsdbTable_Object = MibTable
ospfVirtLocalLsdbTable = _OspfVirtLocalLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 18)
)
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbTable.setReference("OSPF Version 2, Section 12 Link State Advertisements and The OSPF Opaque LSA Option")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbTable.setDescription("The OSPF Process's link-local link state database for virtual links. This table is identical to the OSPF LSDB Table in format, but contains only link-local Link State Advertisements for virtual links. The purpose is to allow link-local LSAs to be displayed for each virtual interface. This table is implemented to support type-9 LSAs that are defined in 'The OSPF Opaque LSA Option'.")
_OspfVirtLocalLsdbEntry_Object = MibTableRow
ospfVirtLocalLsdbEntry = _OspfVirtLocalLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1)
)
ospfVirtLocalLsdbEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfVirtLocalLsdbTransitArea"),
    (0, "OSPF-MIB", "ospfVirtLocalLsdbNeighbor"),
    (0, "OSPF-MIB", "ospfVirtLocalLsdbType"),
    (0, "OSPF-MIB", "ospfVirtLocalLsdbLsid"),
    (0, "OSPF-MIB", "ospfVirtLocalLsdbRouterId"),
)
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbEntry.setDescription("A single link state advertisement.")
_OspfVirtLocalLsdbTransitArea_Type = AreaID
_OspfVirtLocalLsdbTransitArea_Object = MibTableColumn
ospfVirtLocalLsdbTransitArea = _OspfVirtLocalLsdbTransitArea_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 1),
    _OspfVirtLocalLsdbTransitArea_Type()
)
ospfVirtLocalLsdbTransitArea.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbTransitArea.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbTransitArea.setReference("OSPF Version 2, Appendix C.3 Interface parameters")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbTransitArea.setDescription("The transit area that the virtual link traverses. By definition, this is not 0.0.0.0.")
_OspfVirtLocalLsdbNeighbor_Type = RouterID
_OspfVirtLocalLsdbNeighbor_Object = MibTableColumn
ospfVirtLocalLsdbNeighbor = _OspfVirtLocalLsdbNeighbor_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 2),
    _OspfVirtLocalLsdbNeighbor_Type()
)
ospfVirtLocalLsdbNeighbor.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbNeighbor.setReference("OSPF Version 2, Appendix C.3 Interface parameters")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbNeighbor.setDescription("The Router ID of the virtual neighbor.")


class _OspfVirtLocalLsdbType_Type(Integer32):
    """Custom type ospfVirtLocalLsdbType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            9
        )
    )
    namedValues = NamedValues(
        ("localOpaqueLink", 9)
    )


_OspfVirtLocalLsdbType_Type.__name__ = "Integer32"
_OspfVirtLocalLsdbType_Object = MibTableColumn
ospfVirtLocalLsdbType = _OspfVirtLocalLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 3),
    _OspfVirtLocalLsdbType_Type()
)
ospfVirtLocalLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbType.setReference("OSPF Version 2, Appendix A.4.1 The Link State Advertisement header")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format.")
_OspfVirtLocalLsdbLsid_Type = IpAddress
_OspfVirtLocalLsdbLsid_Object = MibTableColumn
ospfVirtLocalLsdbLsid = _OspfVirtLocalLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 4),
    _OspfVirtLocalLsdbLsid_Type()
)
ospfVirtLocalLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbLsid.setReference("OSPF Version 2, Section 12.1.4 Link State ID")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbLsid.setDescription("The Link State ID is an LS Type Specific field containing a 32-bit identifier in IP address format; it identifies the piece of the routing domain that is being described by the advertisement.")
_OspfVirtLocalLsdbRouterId_Type = RouterID
_OspfVirtLocalLsdbRouterId_Object = MibTableColumn
ospfVirtLocalLsdbRouterId = _OspfVirtLocalLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 5),
    _OspfVirtLocalLsdbRouterId_Type()
)
ospfVirtLocalLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbRouterId.setReference("OSPF Version 2, Appendix C.1 Global parameters")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_OspfVirtLocalLsdbSequence_Type = Integer32
_OspfVirtLocalLsdbSequence_Object = MibTableColumn
ospfVirtLocalLsdbSequence = _OspfVirtLocalLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 6),
    _OspfVirtLocalLsdbSequence_Type()
)
ospfVirtLocalLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbSequence.setReference("OSPF Version 2, Section 12.1.6 LS sequence number")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It starts with the value '80000001'h, or -'7FFFFFFF'h, and increments until '7FFFFFFF'h. Thus, a typical sequence number will be very negative. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_OspfVirtLocalLsdbAge_Type = Integer32
_OspfVirtLocalLsdbAge_Object = MibTableColumn
ospfVirtLocalLsdbAge = _OspfVirtLocalLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 7),
    _OspfVirtLocalLsdbAge_Type()
)
ospfVirtLocalLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAge.setReference("OSPF Version 2, Section 12.1.1 LS age")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAge.setDescription("This field is the age of the link state advertisement in seconds.")
_OspfVirtLocalLsdbChecksum_Type = Integer32
_OspfVirtLocalLsdbChecksum_Object = MibTableColumn
ospfVirtLocalLsdbChecksum = _OspfVirtLocalLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 8),
    _OspfVirtLocalLsdbChecksum_Type()
)
ospfVirtLocalLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7 LS checksum")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _OspfVirtLocalLsdbAdvertisement_Type(OctetString):
    """Custom type ospfVirtLocalLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_OspfVirtLocalLsdbAdvertisement_Type.__name__ = "OctetString"
_OspfVirtLocalLsdbAdvertisement_Object = MibTableColumn
ospfVirtLocalLsdbAdvertisement = _OspfVirtLocalLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 14, 18, 1, 9),
    _OspfVirtLocalLsdbAdvertisement_Type()
)
ospfVirtLocalLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAdvertisement.setReference("OSPF Version 2, Section 12 Link State Advertisements. Note that for variable length LSAs, SNMP agents may not be able to return the largest string size.")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_OspfAsLsdbTable_Object = MibTable
ospfAsLsdbTable = _OspfAsLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 19)
)
if mibBuilder.loadTexts:
    ospfAsLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbTable.setReference("OSPF Version 2, Section 12 Link State Advertisements")
if mibBuilder.loadTexts:
    ospfAsLsdbTable.setDescription("The OSPF Process's AS-scope LSA link state database. The database contains the AS-scope Link State Advertisements from throughout the areas that the device is attached to. This table is identical to the OSPF LSDB Table in format, but contains only AS-scope Link State Advertisements. The purpose is to allow AS-scope LSAs to be displayed once for the router rather than once in each non-stub area.")
_OspfAsLsdbEntry_Object = MibTableRow
ospfAsLsdbEntry = _OspfAsLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1)
)
ospfAsLsdbEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfAsLsdbType"),
    (0, "OSPF-MIB", "ospfAsLsdbLsid"),
    (0, "OSPF-MIB", "ospfAsLsdbRouterId"),
)
if mibBuilder.loadTexts:
    ospfAsLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbEntry.setDescription("A single link state advertisement.")


class _OspfAsLsdbType_Type(Integer32):
    """Custom type ospfAsLsdbType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(5,
              11)
        )
    )
    namedValues = NamedValues(
        *(("asExternalLink", 5),
          ("asOpaqueLink", 11))
    )


_OspfAsLsdbType_Type.__name__ = "Integer32"
_OspfAsLsdbType_Object = MibTableColumn
ospfAsLsdbType = _OspfAsLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 1),
    _OspfAsLsdbType_Type()
)
ospfAsLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfAsLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbType.setReference("OSPF Version 2, Appendix A.4.1 The Link State Advertisement header")
if mibBuilder.loadTexts:
    ospfAsLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format.")
_OspfAsLsdbLsid_Type = IpAddress
_OspfAsLsdbLsid_Object = MibTableColumn
ospfAsLsdbLsid = _OspfAsLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 2),
    _OspfAsLsdbLsid_Type()
)
ospfAsLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfAsLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbLsid.setReference("OSPF Version 2, Section 12.1.4 Link State ID")
if mibBuilder.loadTexts:
    ospfAsLsdbLsid.setDescription("The Link State ID is an LS Type Specific field containing either a Router ID or an IP address; it identifies the piece of the routing domain that is being described by the advertisement.")
_OspfAsLsdbRouterId_Type = RouterID
_OspfAsLsdbRouterId_Object = MibTableColumn
ospfAsLsdbRouterId = _OspfAsLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 3),
    _OspfAsLsdbRouterId_Type()
)
ospfAsLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfAsLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbRouterId.setReference("OSPF Version 2, Appendix C.1 Global parameters")
if mibBuilder.loadTexts:
    ospfAsLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_OspfAsLsdbSequence_Type = Integer32
_OspfAsLsdbSequence_Object = MibTableColumn
ospfAsLsdbSequence = _OspfAsLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 4),
    _OspfAsLsdbSequence_Type()
)
ospfAsLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbSequence.setReference("OSPF Version 2, Section 12.1.6 LS sequence number")
if mibBuilder.loadTexts:
    ospfAsLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It starts with the value '80000001'h, or -'7FFFFFFF'h, and increments until '7FFFFFFF'h. Thus, a typical sequence number will be very negative. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_OspfAsLsdbAge_Type = Integer32
_OspfAsLsdbAge_Object = MibTableColumn
ospfAsLsdbAge = _OspfAsLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 5),
    _OspfAsLsdbAge_Type()
)
ospfAsLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfAsLsdbAge.setReference("OSPF Version 2, Section 12.1.1 LS age")
if mibBuilder.loadTexts:
    ospfAsLsdbAge.setDescription("This field is the age of the link state advertisement in seconds.")
_OspfAsLsdbChecksum_Type = Integer32
_OspfAsLsdbChecksum_Object = MibTableColumn
ospfAsLsdbChecksum = _OspfAsLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 6),
    _OspfAsLsdbChecksum_Type()
)
ospfAsLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7 LS checksum")
if mibBuilder.loadTexts:
    ospfAsLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _OspfAsLsdbAdvertisement_Type(OctetString):
    """Custom type ospfAsLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_OspfAsLsdbAdvertisement_Type.__name__ = "OctetString"
_OspfAsLsdbAdvertisement_Object = MibTableColumn
ospfAsLsdbAdvertisement = _OspfAsLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 14, 19, 1, 7),
    _OspfAsLsdbAdvertisement_Type()
)
ospfAsLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAsLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbAdvertisement.setReference("OSPF Version 2, Section 12 Link State Advertisements. Note that for variable length LSAs, SNMP agents may not be able to return the largest string size.")
if mibBuilder.loadTexts:
    ospfAsLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_OspfAreaLsaCountTable_Object = MibTable
ospfAreaLsaCountTable = _OspfAreaLsaCountTable_Object(
    (1, 3, 6, 1, 2, 1, 14, 20)
)
if mibBuilder.loadTexts:
    ospfAreaLsaCountTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCountTable.setDescription("This table maintains per-area, per-LSA-type counters")
_OspfAreaLsaCountEntry_Object = MibTableRow
ospfAreaLsaCountEntry = _OspfAreaLsaCountEntry_Object(
    (1, 3, 6, 1, 2, 1, 14, 20, 1)
)
ospfAreaLsaCountEntry.setIndexNames(
    (0, "OSPF-MIB", "ospfAreaLsaCountAreaId"),
    (0, "OSPF-MIB", "ospfAreaLsaCountLsaType"),
)
if mibBuilder.loadTexts:
    ospfAreaLsaCountEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCountEntry.setDescription("An entry with a number of link advertisements of a given type for a given area.")
_OspfAreaLsaCountAreaId_Type = AreaID
_OspfAreaLsaCountAreaId_Object = MibTableColumn
ospfAreaLsaCountAreaId = _OspfAreaLsaCountAreaId_Object(
    (1, 3, 6, 1, 2, 1, 14, 20, 1, 1),
    _OspfAreaLsaCountAreaId_Type()
)
ospfAreaLsaCountAreaId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfAreaLsaCountAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCountAreaId.setDescription("This entry Area ID.")


class _OspfAreaLsaCountLsaType_Type(Integer32):
    """Custom type ospfAreaLsaCountLsaType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              6,
              7,
              10)
        )
    )
    namedValues = NamedValues(
        *(("routerLink", 1),
          ("networkLink", 2),
          ("summaryLink", 3),
          ("asSummaryLink", 4),
          ("multicastLink", 6),
          ("nssaExternalLink", 7),
          ("areaOpaqueLink", 10))
    )


_OspfAreaLsaCountLsaType_Type.__name__ = "Integer32"
_OspfAreaLsaCountLsaType_Object = MibTableColumn
ospfAreaLsaCountLsaType = _OspfAreaLsaCountLsaType_Object(
    (1, 3, 6, 1, 2, 1, 14, 20, 1, 2),
    _OspfAreaLsaCountLsaType_Type()
)
ospfAreaLsaCountLsaType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfAreaLsaCountLsaType.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCountLsaType.setDescription("This entry LSA type.")
_OspfAreaLsaCountNumber_Type = Gauge32
_OspfAreaLsaCountNumber_Object = MibTableColumn
ospfAreaLsaCountNumber = _OspfAreaLsaCountNumber_Object(
    (1, 3, 6, 1, 2, 1, 14, 20, 1, 3),
    _OspfAreaLsaCountNumber_Type()
)
ospfAreaLsaCountNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfAreaLsaCountNumber.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCountNumber.setDescription("Number of LSAs of a given type for a given area.")

# Managed Objects groups

ospfBasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 1)
)
ospfBasicGroup.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfAdminStat"),
        ("OSPF-MIB", "ospfVersionNumber"),
        ("OSPF-MIB", "ospfAreaBdrRtrStatus"),
        ("OSPF-MIB", "ospfASBdrRtrStatus"),
        ("OSPF-MIB", "ospfExternLsaCount"),
        ("OSPF-MIB", "ospfExternLsaCksumSum"),
        ("OSPF-MIB", "ospfTOSSupport"),
        ("OSPF-MIB", "ospfOriginateNewLsas"),
        ("OSPF-MIB", "ospfRxNewLsas"),
        ("OSPF-MIB", "ospfExtLsdbLimit"),
        ("OSPF-MIB", "ospfMulticastExtensions"),
        ("OSPF-MIB", "ospfExitOverflowInterval"),
        ("OSPF-MIB", "ospfDemandExtensions"))
)
if mibBuilder.loadTexts:
    ospfBasicGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfBasicGroup.setDescription("These objects are used to monitor/manage global OSPF parameters. This object group conforms to RFC 1850.")

ospfAreaGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 2)
)
ospfAreaGroup.setObjects(
      *(("OSPF-MIB", "ospfAreaId"),
        ("OSPF-MIB", "ospfImportAsExtern"),
        ("OSPF-MIB", "ospfSpfRuns"),
        ("OSPF-MIB", "ospfAreaBdrRtrCount"),
        ("OSPF-MIB", "ospfAsBdrRtrCount"),
        ("OSPF-MIB", "ospfAreaLsaCount"),
        ("OSPF-MIB", "ospfAreaLsaCksumSum"),
        ("OSPF-MIB", "ospfAreaSummary"),
        ("OSPF-MIB", "ospfAreaStatus"))
)
if mibBuilder.loadTexts:
    ospfAreaGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfAreaGroup.setDescription("These objects are used for OSPF systems supporting areas per RFC 1850.")

ospfStubAreaGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 3)
)
ospfStubAreaGroup.setObjects(
      *(("OSPF-MIB", "ospfStubAreaId"),
        ("OSPF-MIB", "ospfStubTOS"),
        ("OSPF-MIB", "ospfStubMetric"),
        ("OSPF-MIB", "ospfStubStatus"),
        ("OSPF-MIB", "ospfStubMetricType"))
)
if mibBuilder.loadTexts:
    ospfStubAreaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfStubAreaGroup.setDescription("These objects are used for OSPF systems supporting stub areas.")

ospfLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 4)
)
ospfLsdbGroup.setObjects(
      *(("OSPF-MIB", "ospfLsdbAreaId"),
        ("OSPF-MIB", "ospfLsdbType"),
        ("OSPF-MIB", "ospfLsdbLsid"),
        ("OSPF-MIB", "ospfLsdbRouterId"),
        ("OSPF-MIB", "ospfLsdbSequence"),
        ("OSPF-MIB", "ospfLsdbAge"),
        ("OSPF-MIB", "ospfLsdbChecksum"),
        ("OSPF-MIB", "ospfLsdbAdvertisement"))
)
if mibBuilder.loadTexts:
    ospfLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfLsdbGroup.setDescription("These objects are used for OSPF systems that display their link state database.")

ospfAreaRangeGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 5)
)
ospfAreaRangeGroup.setObjects(
      *(("OSPF-MIB", "ospfAreaRangeAreaId"),
        ("OSPF-MIB", "ospfAreaRangeNet"),
        ("OSPF-MIB", "ospfAreaRangeMask"),
        ("OSPF-MIB", "ospfAreaRangeStatus"),
        ("OSPF-MIB", "ospfAreaRangeEffect"))
)
if mibBuilder.loadTexts:
    ospfAreaRangeGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfAreaRangeGroup.setDescription("These objects are used for non-CIDR OSPF systems that support multiple areas. This object group is obsolete.")

ospfHostGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 6)
)
ospfHostGroup.setObjects(
      *(("OSPF-MIB", "ospfHostIpAddress"),
        ("OSPF-MIB", "ospfHostTOS"),
        ("OSPF-MIB", "ospfHostMetric"),
        ("OSPF-MIB", "ospfHostStatus"),
        ("OSPF-MIB", "ospfHostAreaID"))
)
if mibBuilder.loadTexts:
    ospfHostGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfHostGroup.setDescription("These objects are used for OSPF systems that support attached hosts.")

ospfIfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 7)
)
ospfIfGroup.setObjects(
      *(("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-MIB", "ospfIfAreaId"),
        ("OSPF-MIB", "ospfIfType"),
        ("OSPF-MIB", "ospfIfAdminStat"),
        ("OSPF-MIB", "ospfIfRtrPriority"),
        ("OSPF-MIB", "ospfIfTransitDelay"),
        ("OSPF-MIB", "ospfIfRetransInterval"),
        ("OSPF-MIB", "ospfIfHelloInterval"),
        ("OSPF-MIB", "ospfIfRtrDeadInterval"),
        ("OSPF-MIB", "ospfIfPollInterval"),
        ("OSPF-MIB", "ospfIfState"),
        ("OSPF-MIB", "ospfIfDesignatedRouter"),
        ("OSPF-MIB", "ospfIfBackupDesignatedRouter"),
        ("OSPF-MIB", "ospfIfEvents"),
        ("OSPF-MIB", "ospfIfAuthType"),
        ("OSPF-MIB", "ospfIfAuthKey"),
        ("OSPF-MIB", "ospfIfStatus"),
        ("OSPF-MIB", "ospfIfMulticastForwarding"),
        ("OSPF-MIB", "ospfIfDemand"))
)
if mibBuilder.loadTexts:
    ospfIfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfIfGroup.setDescription("These objects are used to monitor/manage OSPF interfaces. This object group conforms to RFC 1850.")

ospfIfMetricGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 8)
)
ospfIfMetricGroup.setObjects(
      *(("OSPF-MIB", "ospfIfMetricIpAddress"),
        ("OSPF-MIB", "ospfIfMetricAddressLessIf"),
        ("OSPF-MIB", "ospfIfMetricTOS"),
        ("OSPF-MIB", "ospfIfMetricValue"),
        ("OSPF-MIB", "ospfIfMetricStatus"))
)
if mibBuilder.loadTexts:
    ospfIfMetricGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfMetricGroup.setDescription("These objects are used for OSPF systems for supporting interface metrics.")

ospfVirtIfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 9)
)
ospfVirtIfGroup.setObjects(
      *(("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-MIB", "ospfVirtIfTransitDelay"),
        ("OSPF-MIB", "ospfVirtIfRetransInterval"),
        ("OSPF-MIB", "ospfVirtIfHelloInterval"),
        ("OSPF-MIB", "ospfVirtIfRtrDeadInterval"),
        ("OSPF-MIB", "ospfVirtIfState"),
        ("OSPF-MIB", "ospfVirtIfEvents"),
        ("OSPF-MIB", "ospfVirtIfAuthType"),
        ("OSPF-MIB", "ospfVirtIfAuthKey"),
        ("OSPF-MIB", "ospfVirtIfStatus"))
)
if mibBuilder.loadTexts:
    ospfVirtIfGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfVirtIfGroup.setDescription("These objects are used for OSPF systems for supporting virtual interfaces. This object group conforms to RFC 1850.")

ospfNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 10)
)
ospfNbrGroup.setObjects(
      *(("OSPF-MIB", "ospfNbrIpAddr"),
        ("OSPF-MIB", "ospfNbrAddressLessIndex"),
        ("OSPF-MIB", "ospfNbrRtrId"),
        ("OSPF-MIB", "ospfNbrOptions"),
        ("OSPF-MIB", "ospfNbrPriority"),
        ("OSPF-MIB", "ospfNbrState"),
        ("OSPF-MIB", "ospfNbrEvents"),
        ("OSPF-MIB", "ospfNbrLsRetransQLen"),
        ("OSPF-MIB", "ospfNbmaNbrStatus"),
        ("OSPF-MIB", "ospfNbmaNbrPermanence"),
        ("OSPF-MIB", "ospfNbrHelloSuppressed"))
)
if mibBuilder.loadTexts:
    ospfNbrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfNbrGroup.setDescription("These objects are used to monitor/manage OSPF neighbors. This object group conforms to RFC 1850.")

ospfVirtNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 11)
)
ospfVirtNbrGroup.setObjects(
      *(("OSPF-MIB", "ospfVirtNbrArea"),
        ("OSPF-MIB", "ospfVirtNbrRtrId"),
        ("OSPF-MIB", "ospfVirtNbrIpAddr"),
        ("OSPF-MIB", "ospfVirtNbrOptions"),
        ("OSPF-MIB", "ospfVirtNbrState"),
        ("OSPF-MIB", "ospfVirtNbrEvents"),
        ("OSPF-MIB", "ospfVirtNbrLsRetransQLen"),
        ("OSPF-MIB", "ospfVirtNbrHelloSuppressed"))
)
if mibBuilder.loadTexts:
    ospfVirtNbrGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfVirtNbrGroup.setDescription("These objects are used to monitor/manage OSPF virtual neighbors. This object group conforms to RFC 1850.")

ospfExtLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 12)
)
ospfExtLsdbGroup.setObjects(
      *(("OSPF-MIB", "ospfExtLsdbType"),
        ("OSPF-MIB", "ospfExtLsdbLsid"),
        ("OSPF-MIB", "ospfExtLsdbRouterId"),
        ("OSPF-MIB", "ospfExtLsdbSequence"),
        ("OSPF-MIB", "ospfExtLsdbAge"),
        ("OSPF-MIB", "ospfExtLsdbChecksum"),
        ("OSPF-MIB", "ospfExtLsdbAdvertisement"))
)
if mibBuilder.loadTexts:
    ospfExtLsdbGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfExtLsdbGroup.setDescription("These objects are used for OSPF systems that display their link state database. This object group conforms to RFC 1850. This object group is replaced by the ospfAsLsdbGroup in order to support any AS-scope LSA type in a single table.")

ospfAreaAggregateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 13)
)
ospfAreaAggregateGroup.setObjects(
      *(("OSPF-MIB", "ospfAreaAggregateAreaID"),
        ("OSPF-MIB", "ospfAreaAggregateLsdbType"),
        ("OSPF-MIB", "ospfAreaAggregateNet"),
        ("OSPF-MIB", "ospfAreaAggregateMask"),
        ("OSPF-MIB", "ospfAreaAggregateStatus"),
        ("OSPF-MIB", "ospfAreaAggregateEffect"))
)
if mibBuilder.loadTexts:
    ospfAreaAggregateGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ospfAreaAggregateGroup.setDescription("These objects are used for OSPF systems to support network prefix aggregation across areas.")

ospfLocalLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 14)
)
ospfLocalLsdbGroup.setObjects(
      *(("OSPF-MIB", "ospfLocalLsdbSequence"),
        ("OSPF-MIB", "ospfLocalLsdbAge"),
        ("OSPF-MIB", "ospfLocalLsdbChecksum"),
        ("OSPF-MIB", "ospfLocalLsdbAdvertisement"))
)
if mibBuilder.loadTexts:
    ospfLocalLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfLocalLsdbGroup.setDescription("These objects are used for OSPF systems that display their link-local link state databases for non-virtual links.")

ospfVirtLocalLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 15)
)
ospfVirtLocalLsdbGroup.setObjects(
      *(("OSPF-MIB", "ospfVirtLocalLsdbSequence"),
        ("OSPF-MIB", "ospfVirtLocalLsdbAge"),
        ("OSPF-MIB", "ospfVirtLocalLsdbChecksum"),
        ("OSPF-MIB", "ospfVirtLocalLsdbAdvertisement"))
)
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtLocalLsdbGroup.setDescription("These objects are used for OSPF systems that display their link-local link state databases for virtual links.")

ospfAsLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 16)
)
ospfAsLsdbGroup.setObjects(
      *(("OSPF-MIB", "ospfAsLsdbSequence"),
        ("OSPF-MIB", "ospfAsLsdbAge"),
        ("OSPF-MIB", "ospfAsLsdbChecksum"),
        ("OSPF-MIB", "ospfAsLsdbAdvertisement"))
)
if mibBuilder.loadTexts:
    ospfAsLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfAsLsdbGroup.setDescription("These objects are used for OSPF systems that display their AS-scope link state database.")

ospfBasicGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 17)
)
ospfBasicGroup2.setObjects(
      *(("OSPF-MIB", "ospfRouterId"),
        ("OSPF-MIB", "ospfAdminStat"),
        ("OSPF-MIB", "ospfVersionNumber"),
        ("OSPF-MIB", "ospfAreaBdrRtrStatus"),
        ("OSPF-MIB", "ospfASBdrRtrStatus"),
        ("OSPF-MIB", "ospfExternLsaCount"),
        ("OSPF-MIB", "ospfExternLsaCksumSum"),
        ("OSPF-MIB", "ospfTOSSupport"),
        ("OSPF-MIB", "ospfOriginateNewLsas"),
        ("OSPF-MIB", "ospfRxNewLsas"),
        ("OSPF-MIB", "ospfExtLsdbLimit"),
        ("OSPF-MIB", "ospfMulticastExtensions"),
        ("OSPF-MIB", "ospfExitOverflowInterval"),
        ("OSPF-MIB", "ospfDemandExtensions"),
        ("OSPF-MIB", "ospfRFC1583Compatibility"),
        ("OSPF-MIB", "ospfOpaqueLsaSupport"),
        ("OSPF-MIB", "ospfReferenceBandwidth"),
        ("OSPF-MIB", "ospfRestartSupport"),
        ("OSPF-MIB", "ospfRestartInterval"),
        ("OSPF-MIB", "ospfRestartStrictLsaChecking"),
        ("OSPF-MIB", "ospfRestartStatus"),
        ("OSPF-MIB", "ospfRestartAge"),
        ("OSPF-MIB", "ospfRestartExitReason"),
        ("OSPF-MIB", "ospfAsLsaCount"),
        ("OSPF-MIB", "ospfAsLsaCksumSum"),
        ("OSPF-MIB", "ospfStubRouterSupport"),
        ("OSPF-MIB", "ospfStubRouterAdvertisement"),
        ("OSPF-MIB", "ospfDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ospfBasicGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfBasicGroup2.setDescription("These objects are used to monitor/manage OSPF global parameters.")

ospfAreaGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 18)
)
ospfAreaGroup2.setObjects(
      *(("OSPF-MIB", "ospfAreaId"),
        ("OSPF-MIB", "ospfImportAsExtern"),
        ("OSPF-MIB", "ospfSpfRuns"),
        ("OSPF-MIB", "ospfAreaBdrRtrCount"),
        ("OSPF-MIB", "ospfAsBdrRtrCount"),
        ("OSPF-MIB", "ospfAreaLsaCount"),
        ("OSPF-MIB", "ospfAreaLsaCksumSum"),
        ("OSPF-MIB", "ospfAreaSummary"),
        ("OSPF-MIB", "ospfAreaStatus"),
        ("OSPF-MIB", "ospfAreaNssaTranslatorRole"),
        ("OSPF-MIB", "ospfAreaNssaTranslatorState"),
        ("OSPF-MIB", "ospfAreaNssaTranslatorStabilityInterval"),
        ("OSPF-MIB", "ospfAreaNssaTranslatorEvents"))
)
if mibBuilder.loadTexts:
    ospfAreaGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaGroup2.setDescription("These objects are used by OSPF systems to support areas.")

ospfIfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 19)
)
ospfIfGroup2.setObjects(
      *(("OSPF-MIB", "ospfIfIpAddress"),
        ("OSPF-MIB", "ospfAddressLessIf"),
        ("OSPF-MIB", "ospfIfAreaId"),
        ("OSPF-MIB", "ospfIfType"),
        ("OSPF-MIB", "ospfIfAdminStat"),
        ("OSPF-MIB", "ospfIfRtrPriority"),
        ("OSPF-MIB", "ospfIfTransitDelay"),
        ("OSPF-MIB", "ospfIfRetransInterval"),
        ("OSPF-MIB", "ospfIfHelloInterval"),
        ("OSPF-MIB", "ospfIfRtrDeadInterval"),
        ("OSPF-MIB", "ospfIfPollInterval"),
        ("OSPF-MIB", "ospfIfState"),
        ("OSPF-MIB", "ospfIfDesignatedRouter"),
        ("OSPF-MIB", "ospfIfBackupDesignatedRouter"),
        ("OSPF-MIB", "ospfIfEvents"),
        ("OSPF-MIB", "ospfIfAuthType"),
        ("OSPF-MIB", "ospfIfAuthKey"),
        ("OSPF-MIB", "ospfIfStatus"),
        ("OSPF-MIB", "ospfIfMulticastForwarding"),
        ("OSPF-MIB", "ospfIfDemand"),
        ("OSPF-MIB", "ospfIfLsaCount"),
        ("OSPF-MIB", "ospfIfLsaCksumSum"))
)
if mibBuilder.loadTexts:
    ospfIfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfIfGroup2.setDescription("These objects are used to monitor/manage OSPF interfaces.")

ospfVirtIfGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 20)
)
ospfVirtIfGroup2.setObjects(
      *(("OSPF-MIB", "ospfVirtIfAreaId"),
        ("OSPF-MIB", "ospfVirtIfNeighbor"),
        ("OSPF-MIB", "ospfVirtIfTransitDelay"),
        ("OSPF-MIB", "ospfVirtIfRetransInterval"),
        ("OSPF-MIB", "ospfVirtIfHelloInterval"),
        ("OSPF-MIB", "ospfVirtIfRtrDeadInterval"),
        ("OSPF-MIB", "ospfVirtIfState"),
        ("OSPF-MIB", "ospfVirtIfEvents"),
        ("OSPF-MIB", "ospfVirtIfAuthType"),
        ("OSPF-MIB", "ospfVirtIfAuthKey"),
        ("OSPF-MIB", "ospfVirtIfStatus"),
        ("OSPF-MIB", "ospfVirtIfLsaCount"),
        ("OSPF-MIB", "ospfVirtIfLsaCksumSum"),
        ("OSPF-MIB", "ospfIfDesignatedRouterId"),
        ("OSPF-MIB", "ospfIfBackupDesignatedRouterId"))
)
if mibBuilder.loadTexts:
    ospfVirtIfGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtIfGroup2.setDescription("These objects are used to monitor/manage OSPF virtual interfaces.")

ospfNbrGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 21)
)
ospfNbrGroup2.setObjects(
      *(("OSPF-MIB", "ospfNbrIpAddr"),
        ("OSPF-MIB", "ospfNbrAddressLessIndex"),
        ("OSPF-MIB", "ospfNbrRtrId"),
        ("OSPF-MIB", "ospfNbrOptions"),
        ("OSPF-MIB", "ospfNbrPriority"),
        ("OSPF-MIB", "ospfNbrState"),
        ("OSPF-MIB", "ospfNbrEvents"),
        ("OSPF-MIB", "ospfNbrLsRetransQLen"),
        ("OSPF-MIB", "ospfNbmaNbrStatus"),
        ("OSPF-MIB", "ospfNbmaNbrPermanence"),
        ("OSPF-MIB", "ospfNbrHelloSuppressed"),
        ("OSPF-MIB", "ospfNbrRestartHelperStatus"),
        ("OSPF-MIB", "ospfNbrRestartHelperAge"),
        ("OSPF-MIB", "ospfNbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfNbrGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfNbrGroup2.setDescription("These objects are used to monitor/manage OSPF neighbors.")

ospfVirtNbrGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 22)
)
ospfVirtNbrGroup2.setObjects(
      *(("OSPF-MIB", "ospfVirtNbrArea"),
        ("OSPF-MIB", "ospfVirtNbrRtrId"),
        ("OSPF-MIB", "ospfVirtNbrIpAddr"),
        ("OSPF-MIB", "ospfVirtNbrOptions"),
        ("OSPF-MIB", "ospfVirtNbrState"),
        ("OSPF-MIB", "ospfVirtNbrEvents"),
        ("OSPF-MIB", "ospfVirtNbrLsRetransQLen"),
        ("OSPF-MIB", "ospfVirtNbrHelloSuppressed"),
        ("OSPF-MIB", "ospfVirtNbrRestartHelperStatus"),
        ("OSPF-MIB", "ospfVirtNbrRestartHelperAge"),
        ("OSPF-MIB", "ospfVirtNbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfVirtNbrGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfVirtNbrGroup2.setDescription("These objects are used to monitor/manage OSPF virtual neighbors.")

ospfAreaAggregateGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 23)
)
ospfAreaAggregateGroup2.setObjects(
      *(("OSPF-MIB", "ospfAreaAggregateAreaID"),
        ("OSPF-MIB", "ospfAreaAggregateLsdbType"),
        ("OSPF-MIB", "ospfAreaAggregateNet"),
        ("OSPF-MIB", "ospfAreaAggregateMask"),
        ("OSPF-MIB", "ospfAreaAggregateStatus"),
        ("OSPF-MIB", "ospfAreaAggregateEffect"),
        ("OSPF-MIB", "ospfAreaAggregateExtRouteTag"))
)
if mibBuilder.loadTexts:
    ospfAreaAggregateGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaAggregateGroup2.setDescription("These objects are used for OSPF systems to support network prefix aggregation across areas.")

ospfAreaLsaCountGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 24)
)
ospfAreaLsaCountGroup.setObjects(
    ("OSPF-MIB", "ospfAreaLsaCountNumber")
)
if mibBuilder.loadTexts:
    ospfAreaLsaCountGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfAreaLsaCountGroup.setDescription("These objects are used for OSPF systems that display per-area, per-LSA-type counters.")

ospfHostGroup2 = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 25)
)
ospfHostGroup2.setObjects(
      *(("OSPF-MIB", "ospfHostIpAddress"),
        ("OSPF-MIB", "ospfHostTOS"),
        ("OSPF-MIB", "ospfHostMetric"),
        ("OSPF-MIB", "ospfHostStatus"),
        ("OSPF-MIB", "ospfHostCfgAreaID"))
)
if mibBuilder.loadTexts:
    ospfHostGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ospfHostGroup2.setDescription("These objects are used for OSPF systems that support attached hosts.")

ospfObsoleteGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 14, 15, 1, 26)
)
ospfObsoleteGroup.setObjects(
    ("OSPF-MIB", "ospfAuthType")
)
if mibBuilder.loadTexts:
    ospfObsoleteGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ospfObsoleteGroup.setDescription("These objects are obsolete and are no longer required for OSPF systems. They are placed into this group for SMI conformance.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ospfCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 14, 15, 2, 1)
)
ospfCompliance.setObjects(
      *(("OSPF-MIB", "ospfBasicGroup"),
        ("OSPF-MIB", "ospfAreaGroup"),
        ("OSPF-MIB", "ospfStubAreaGroup"),
        ("OSPF-MIB", "ospfIfGroup"),
        ("OSPF-MIB", "ospfIfMetricGroup"),
        ("OSPF-MIB", "ospfVirtIfGroup"),
        ("OSPF-MIB", "ospfNbrGroup"),
        ("OSPF-MIB", "ospfVirtNbrGroup"),
        ("OSPF-MIB", "ospfAreaAggregateGroup"),
        ("OSPF-MIB", "ospfHostGroup"),
        ("OSPF-MIB", "ospfLsdbGroup"),
        ("OSPF-MIB", "ospfExtLsdbGroup"))
)
if mibBuilder.loadTexts:
    ospfCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ospfCompliance.setDescription("The compliance statement for OSPF systems conforming to RFC 1850.")

ospfCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 14, 15, 2, 2)
)
ospfCompliance2.setObjects(
      *(("OSPF-MIB", "ospfBasicGroup2"),
        ("OSPF-MIB", "ospfAreaGroup2"),
        ("OSPF-MIB", "ospfStubAreaGroup"),
        ("OSPF-MIB", "ospfIfGroup2"),
        ("OSPF-MIB", "ospfIfMetricGroup"),
        ("OSPF-MIB", "ospfVirtIfGroup2"),
        ("OSPF-MIB", "ospfNbrGroup2"),
        ("OSPF-MIB", "ospfVirtNbrGroup2"),
        ("OSPF-MIB", "ospfAreaAggregateGroup2"),
        ("OSPF-MIB", "ospfHostGroup2"),
        ("OSPF-MIB", "ospfLsdbGroup"),
        ("OSPF-MIB", "ospfAsLsdbGroup"),
        ("OSPF-MIB", "ospfLocalLsdbGroup"),
        ("OSPF-MIB", "ospfVirtLocalLsdbGroup"),
        ("OSPF-MIB", "ospfAreaLsaCountGroup"))
)
if mibBuilder.loadTexts:
    ospfCompliance2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfCompliance2.setDescription("The compliance statement.")

ospfComplianceObsolete = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 14, 15, 2, 3)
)
ospfComplianceObsolete.setObjects(
      *(("OSPF-MIB", "ospfAreaRangeGroup"),
        ("OSPF-MIB", "ospfObsoleteGroup"))
)
if mibBuilder.loadTexts:
    ospfComplianceObsolete.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ospfComplianceObsolete.setDescription("Contains obsolete object groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "OSPF-MIB",
    **{"AreaID": AreaID,
       "RouterID": RouterID,
       "Metric": Metric,
       "BigMetric": BigMetric,
       "Status": Status,
       "PositiveInteger": PositiveInteger,
       "HelloRange": HelloRange,
       "UpToMaxAge": UpToMaxAge,
       "DesignatedRouterPriority": DesignatedRouterPriority,
       "TOSType": TOSType,
       "OspfAuthenticationType": OspfAuthenticationType,
       "ospf": ospf,
       "ospfGeneralGroup": ospfGeneralGroup,
       "ospfRouterId": ospfRouterId,
       "ospfAdminStat": ospfAdminStat,
       "ospfVersionNumber": ospfVersionNumber,
       "ospfAreaBdrRtrStatus": ospfAreaBdrRtrStatus,
       "ospfASBdrRtrStatus": ospfASBdrRtrStatus,
       "ospfExternLsaCount": ospfExternLsaCount,
       "ospfExternLsaCksumSum": ospfExternLsaCksumSum,
       "ospfTOSSupport": ospfTOSSupport,
       "ospfOriginateNewLsas": ospfOriginateNewLsas,
       "ospfRxNewLsas": ospfRxNewLsas,
       "ospfExtLsdbLimit": ospfExtLsdbLimit,
       "ospfMulticastExtensions": ospfMulticastExtensions,
       "ospfExitOverflowInterval": ospfExitOverflowInterval,
       "ospfDemandExtensions": ospfDemandExtensions,
       "ospfRFC1583Compatibility": ospfRFC1583Compatibility,
       "ospfOpaqueLsaSupport": ospfOpaqueLsaSupport,
       "ospfReferenceBandwidth": ospfReferenceBandwidth,
       "ospfRestartSupport": ospfRestartSupport,
       "ospfRestartInterval": ospfRestartInterval,
       "ospfRestartStrictLsaChecking": ospfRestartStrictLsaChecking,
       "ospfRestartStatus": ospfRestartStatus,
       "ospfRestartAge": ospfRestartAge,
       "ospfRestartExitReason": ospfRestartExitReason,
       "ospfAsLsaCount": ospfAsLsaCount,
       "ospfAsLsaCksumSum": ospfAsLsaCksumSum,
       "ospfStubRouterSupport": ospfStubRouterSupport,
       "ospfStubRouterAdvertisement": ospfStubRouterAdvertisement,
       "ospfDiscontinuityTime": ospfDiscontinuityTime,
       "ospfAreaTable": ospfAreaTable,
       "ospfAreaEntry": ospfAreaEntry,
       "ospfAreaId": ospfAreaId,
       "ospfAuthType": ospfAuthType,
       "ospfImportAsExtern": ospfImportAsExtern,
       "ospfSpfRuns": ospfSpfRuns,
       "ospfAreaBdrRtrCount": ospfAreaBdrRtrCount,
       "ospfAsBdrRtrCount": ospfAsBdrRtrCount,
       "ospfAreaLsaCount": ospfAreaLsaCount,
       "ospfAreaLsaCksumSum": ospfAreaLsaCksumSum,
       "ospfAreaSummary": ospfAreaSummary,
       "ospfAreaStatus": ospfAreaStatus,
       "ospfAreaNssaTranslatorRole": ospfAreaNssaTranslatorRole,
       "ospfAreaNssaTranslatorState": ospfAreaNssaTranslatorState,
       "ospfAreaNssaTranslatorStabilityInterval": ospfAreaNssaTranslatorStabilityInterval,
       "ospfAreaNssaTranslatorEvents": ospfAreaNssaTranslatorEvents,
       "ospfStubAreaTable": ospfStubAreaTable,
       "ospfStubAreaEntry": ospfStubAreaEntry,
       "ospfStubAreaId": ospfStubAreaId,
       "ospfStubTOS": ospfStubTOS,
       "ospfStubMetric": ospfStubMetric,
       "ospfStubStatus": ospfStubStatus,
       "ospfStubMetricType": ospfStubMetricType,
       "ospfLsdbTable": ospfLsdbTable,
       "ospfLsdbEntry": ospfLsdbEntry,
       "ospfLsdbAreaId": ospfLsdbAreaId,
       "ospfLsdbType": ospfLsdbType,
       "ospfLsdbLsid": ospfLsdbLsid,
       "ospfLsdbRouterId": ospfLsdbRouterId,
       "ospfLsdbSequence": ospfLsdbSequence,
       "ospfLsdbAge": ospfLsdbAge,
       "ospfLsdbChecksum": ospfLsdbChecksum,
       "ospfLsdbAdvertisement": ospfLsdbAdvertisement,
       "ospfAreaRangeTable": ospfAreaRangeTable,
       "ospfAreaRangeEntry": ospfAreaRangeEntry,
       "ospfAreaRangeAreaId": ospfAreaRangeAreaId,
       "ospfAreaRangeNet": ospfAreaRangeNet,
       "ospfAreaRangeMask": ospfAreaRangeMask,
       "ospfAreaRangeStatus": ospfAreaRangeStatus,
       "ospfAreaRangeEffect": ospfAreaRangeEffect,
       "ospfHostTable": ospfHostTable,
       "ospfHostEntry": ospfHostEntry,
       "ospfHostIpAddress": ospfHostIpAddress,
       "ospfHostTOS": ospfHostTOS,
       "ospfHostMetric": ospfHostMetric,
       "ospfHostStatus": ospfHostStatus,
       "ospfHostAreaID": ospfHostAreaID,
       "ospfHostCfgAreaID": ospfHostCfgAreaID,
       "ospfIfTable": ospfIfTable,
       "ospfIfEntry": ospfIfEntry,
       "ospfIfIpAddress": ospfIfIpAddress,
       "ospfAddressLessIf": ospfAddressLessIf,
       "ospfIfAreaId": ospfIfAreaId,
       "ospfIfType": ospfIfType,
       "ospfIfAdminStat": ospfIfAdminStat,
       "ospfIfRtrPriority": ospfIfRtrPriority,
       "ospfIfTransitDelay": ospfIfTransitDelay,
       "ospfIfRetransInterval": ospfIfRetransInterval,
       "ospfIfHelloInterval": ospfIfHelloInterval,
       "ospfIfRtrDeadInterval": ospfIfRtrDeadInterval,
       "ospfIfPollInterval": ospfIfPollInterval,
       "ospfIfState": ospfIfState,
       "ospfIfDesignatedRouter": ospfIfDesignatedRouter,
       "ospfIfBackupDesignatedRouter": ospfIfBackupDesignatedRouter,
       "ospfIfEvents": ospfIfEvents,
       "ospfIfAuthKey": ospfIfAuthKey,
       "ospfIfStatus": ospfIfStatus,
       "ospfIfMulticastForwarding": ospfIfMulticastForwarding,
       "ospfIfDemand": ospfIfDemand,
       "ospfIfAuthType": ospfIfAuthType,
       "ospfIfLsaCount": ospfIfLsaCount,
       "ospfIfLsaCksumSum": ospfIfLsaCksumSum,
       "ospfIfDesignatedRouterId": ospfIfDesignatedRouterId,
       "ospfIfBackupDesignatedRouterId": ospfIfBackupDesignatedRouterId,
       "ospfIfMetricTable": ospfIfMetricTable,
       "ospfIfMetricEntry": ospfIfMetricEntry,
       "ospfIfMetricIpAddress": ospfIfMetricIpAddress,
       "ospfIfMetricAddressLessIf": ospfIfMetricAddressLessIf,
       "ospfIfMetricTOS": ospfIfMetricTOS,
       "ospfIfMetricValue": ospfIfMetricValue,
       "ospfIfMetricStatus": ospfIfMetricStatus,
       "ospfVirtIfTable": ospfVirtIfTable,
       "ospfVirtIfEntry": ospfVirtIfEntry,
       "ospfVirtIfAreaId": ospfVirtIfAreaId,
       "ospfVirtIfNeighbor": ospfVirtIfNeighbor,
       "ospfVirtIfTransitDelay": ospfVirtIfTransitDelay,
       "ospfVirtIfRetransInterval": ospfVirtIfRetransInterval,
       "ospfVirtIfHelloInterval": ospfVirtIfHelloInterval,
       "ospfVirtIfRtrDeadInterval": ospfVirtIfRtrDeadInterval,
       "ospfVirtIfState": ospfVirtIfState,
       "ospfVirtIfEvents": ospfVirtIfEvents,
       "ospfVirtIfAuthKey": ospfVirtIfAuthKey,
       "ospfVirtIfStatus": ospfVirtIfStatus,
       "ospfVirtIfAuthType": ospfVirtIfAuthType,
       "ospfVirtIfLsaCount": ospfVirtIfLsaCount,
       "ospfVirtIfLsaCksumSum": ospfVirtIfLsaCksumSum,
       "ospfNbrTable": ospfNbrTable,
       "ospfNbrEntry": ospfNbrEntry,
       "ospfNbrIpAddr": ospfNbrIpAddr,
       "ospfNbrAddressLessIndex": ospfNbrAddressLessIndex,
       "ospfNbrRtrId": ospfNbrRtrId,
       "ospfNbrOptions": ospfNbrOptions,
       "ospfNbrPriority": ospfNbrPriority,
       "ospfNbrState": ospfNbrState,
       "ospfNbrEvents": ospfNbrEvents,
       "ospfNbrLsRetransQLen": ospfNbrLsRetransQLen,
       "ospfNbmaNbrStatus": ospfNbmaNbrStatus,
       "ospfNbmaNbrPermanence": ospfNbmaNbrPermanence,
       "ospfNbrHelloSuppressed": ospfNbrHelloSuppressed,
       "ospfNbrRestartHelperStatus": ospfNbrRestartHelperStatus,
       "ospfNbrRestartHelperAge": ospfNbrRestartHelperAge,
       "ospfNbrRestartHelperExitReason": ospfNbrRestartHelperExitReason,
       "ospfVirtNbrTable": ospfVirtNbrTable,
       "ospfVirtNbrEntry": ospfVirtNbrEntry,
       "ospfVirtNbrArea": ospfVirtNbrArea,
       "ospfVirtNbrRtrId": ospfVirtNbrRtrId,
       "ospfVirtNbrIpAddr": ospfVirtNbrIpAddr,
       "ospfVirtNbrOptions": ospfVirtNbrOptions,
       "ospfVirtNbrState": ospfVirtNbrState,
       "ospfVirtNbrEvents": ospfVirtNbrEvents,
       "ospfVirtNbrLsRetransQLen": ospfVirtNbrLsRetransQLen,
       "ospfVirtNbrHelloSuppressed": ospfVirtNbrHelloSuppressed,
       "ospfVirtNbrRestartHelperStatus": ospfVirtNbrRestartHelperStatus,
       "ospfVirtNbrRestartHelperAge": ospfVirtNbrRestartHelperAge,
       "ospfVirtNbrRestartHelperExitReason": ospfVirtNbrRestartHelperExitReason,
       "ospfExtLsdbTable": ospfExtLsdbTable,
       "ospfExtLsdbEntry": ospfExtLsdbEntry,
       "ospfExtLsdbType": ospfExtLsdbType,
       "ospfExtLsdbLsid": ospfExtLsdbLsid,
       "ospfExtLsdbRouterId": ospfExtLsdbRouterId,
       "ospfExtLsdbSequence": ospfExtLsdbSequence,
       "ospfExtLsdbAge": ospfExtLsdbAge,
       "ospfExtLsdbChecksum": ospfExtLsdbChecksum,
       "ospfExtLsdbAdvertisement": ospfExtLsdbAdvertisement,
       "ospfRouteGroup": ospfRouteGroup,
       "ospfIntraArea": ospfIntraArea,
       "ospfInterArea": ospfInterArea,
       "ospfExternalType1": ospfExternalType1,
       "ospfExternalType2": ospfExternalType2,
       "ospfAreaAggregateTable": ospfAreaAggregateTable,
       "ospfAreaAggregateEntry": ospfAreaAggregateEntry,
       "ospfAreaAggregateAreaID": ospfAreaAggregateAreaID,
       "ospfAreaAggregateLsdbType": ospfAreaAggregateLsdbType,
       "ospfAreaAggregateNet": ospfAreaAggregateNet,
       "ospfAreaAggregateMask": ospfAreaAggregateMask,
       "ospfAreaAggregateStatus": ospfAreaAggregateStatus,
       "ospfAreaAggregateEffect": ospfAreaAggregateEffect,
       "ospfAreaAggregateExtRouteTag": ospfAreaAggregateExtRouteTag,
       "ospfConformance": ospfConformance,
       "ospfGroups": ospfGroups,
       "ospfBasicGroup": ospfBasicGroup,
       "ospfAreaGroup": ospfAreaGroup,
       "ospfStubAreaGroup": ospfStubAreaGroup,
       "ospfLsdbGroup": ospfLsdbGroup,
       "ospfAreaRangeGroup": ospfAreaRangeGroup,
       "ospfHostGroup": ospfHostGroup,
       "ospfIfGroup": ospfIfGroup,
       "ospfIfMetricGroup": ospfIfMetricGroup,
       "ospfVirtIfGroup": ospfVirtIfGroup,
       "ospfNbrGroup": ospfNbrGroup,
       "ospfVirtNbrGroup": ospfVirtNbrGroup,
       "ospfExtLsdbGroup": ospfExtLsdbGroup,
       "ospfAreaAggregateGroup": ospfAreaAggregateGroup,
       "ospfLocalLsdbGroup": ospfLocalLsdbGroup,
       "ospfVirtLocalLsdbGroup": ospfVirtLocalLsdbGroup,
       "ospfAsLsdbGroup": ospfAsLsdbGroup,
       "ospfBasicGroup2": ospfBasicGroup2,
       "ospfAreaGroup2": ospfAreaGroup2,
       "ospfIfGroup2": ospfIfGroup2,
       "ospfVirtIfGroup2": ospfVirtIfGroup2,
       "ospfNbrGroup2": ospfNbrGroup2,
       "ospfVirtNbrGroup2": ospfVirtNbrGroup2,
       "ospfAreaAggregateGroup2": ospfAreaAggregateGroup2,
       "ospfAreaLsaCountGroup": ospfAreaLsaCountGroup,
       "ospfHostGroup2": ospfHostGroup2,
       "ospfObsoleteGroup": ospfObsoleteGroup,
       "ospfCompliances": ospfCompliances,
       "ospfCompliance": ospfCompliance,
       "ospfCompliance2": ospfCompliance2,
       "ospfComplianceObsolete": ospfComplianceObsolete,
       "ospfLocalLsdbTable": ospfLocalLsdbTable,
       "ospfLocalLsdbEntry": ospfLocalLsdbEntry,
       "ospfLocalLsdbIpAddress": ospfLocalLsdbIpAddress,
       "ospfLocalLsdbAddressLessIf": ospfLocalLsdbAddressLessIf,
       "ospfLocalLsdbType": ospfLocalLsdbType,
       "ospfLocalLsdbLsid": ospfLocalLsdbLsid,
       "ospfLocalLsdbRouterId": ospfLocalLsdbRouterId,
       "ospfLocalLsdbSequence": ospfLocalLsdbSequence,
       "ospfLocalLsdbAge": ospfLocalLsdbAge,
       "ospfLocalLsdbChecksum": ospfLocalLsdbChecksum,
       "ospfLocalLsdbAdvertisement": ospfLocalLsdbAdvertisement,
       "ospfVirtLocalLsdbTable": ospfVirtLocalLsdbTable,
       "ospfVirtLocalLsdbEntry": ospfVirtLocalLsdbEntry,
       "ospfVirtLocalLsdbTransitArea": ospfVirtLocalLsdbTransitArea,
       "ospfVirtLocalLsdbNeighbor": ospfVirtLocalLsdbNeighbor,
       "ospfVirtLocalLsdbType": ospfVirtLocalLsdbType,
       "ospfVirtLocalLsdbLsid": ospfVirtLocalLsdbLsid,
       "ospfVirtLocalLsdbRouterId": ospfVirtLocalLsdbRouterId,
       "ospfVirtLocalLsdbSequence": ospfVirtLocalLsdbSequence,
       "ospfVirtLocalLsdbAge": ospfVirtLocalLsdbAge,
       "ospfVirtLocalLsdbChecksum": ospfVirtLocalLsdbChecksum,
       "ospfVirtLocalLsdbAdvertisement": ospfVirtLocalLsdbAdvertisement,
       "ospfAsLsdbTable": ospfAsLsdbTable,
       "ospfAsLsdbEntry": ospfAsLsdbEntry,
       "ospfAsLsdbType": ospfAsLsdbType,
       "ospfAsLsdbLsid": ospfAsLsdbLsid,
       "ospfAsLsdbRouterId": ospfAsLsdbRouterId,
       "ospfAsLsdbSequence": ospfAsLsdbSequence,
       "ospfAsLsdbAge": ospfAsLsdbAge,
       "ospfAsLsdbChecksum": ospfAsLsdbChecksum,
       "ospfAsLsdbAdvertisement": ospfAsLsdbAdvertisement,
       "ospfAreaLsaCountTable": ospfAreaLsaCountTable,
       "ospfAreaLsaCountEntry": ospfAreaLsaCountEntry,
       "ospfAreaLsaCountAreaId": ospfAreaLsaCountAreaId,
       "ospfAreaLsaCountLsaType": ospfAreaLsaCountLsaType,
       "ospfAreaLsaCountNumber": ospfAreaLsaCountNumber}
)
