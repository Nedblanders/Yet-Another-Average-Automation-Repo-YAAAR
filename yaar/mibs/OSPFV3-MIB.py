# SNMP MIB module (OSPFV3-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\OSPFV3-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:36:37 2026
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

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

(InetAddress,
 InetAddressIPv6,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressIPv6",
    "InetAddressPrefixLength",
    "InetAddressType")

(BigMetric,
 DesignatedRouterPriority,
 HelloRange,
 Metric,
 Status) = mibBuilder.importSymbols(
    "OSPF-MIB",
    "BigMetric",
    "DesignatedRouterPriority",
    "HelloRange",
    "Metric",
    "Status")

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

ospfv3MIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 191)
)
if mibBuilder.loadTexts:
    ospfv3MIB.setRevisions(
        ("2009-08-13 00:00",)
    )
if mibBuilder.loadTexts:
    ospfv3MIB.setLastUpdated("200908130000Z")
if mibBuilder.loadTexts:
    ospfv3MIB.setOrganization("IETF OSPF Working Group")
if mibBuilder.loadTexts:
    ospfv3MIB.setContactInfo("WG E-Mail: ospf@ietf.org WG Chairs: Acee Lindem acee@redback.com Abhay Roy akr@cisco.com Editors: Dan Joyal Nortel 600 Technology Park Drive Billerica, MA 01821, USA djoyal@nortel.com Vishwas Manral IP Infusion Almora, Uttarakhand India vishwas@ipinfusion.com")
if mibBuilder.loadTexts:
    ospfv3MIB.setDescription("The MIB module for OSPF version 3. Copyright (c) 2009 IETF Trust and the persons identified as authors of the code. All rights reserved. Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met: - Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer. - Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution. - Neither the name of Internet Society, IETF or IETF Trust, nor the names of specific contributors, may be used to endorse or promote products derived from this software without specific prior written permission. THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS 'AS IS' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE. This version of this MIB module is part of RFC 5643; see the RFC itself for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Ospfv3UpToRefreshIntervalTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1800),
    )

    if mibBuilder.loadTexts:
        description = "The values one might be able to configure for variables bounded by the Refresh Interval."
    if mibBuilder.loadTexts:
        reference = "OSPF Version 2, Appendix B, Architectural Constants"


class Ospfv3DeadIntervalRangeTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "The range, in seconds, of dead interval value."
    if mibBuilder.loadTexts:
        reference = "OSPF for IPv6, Appendix C.3, Router Interface Parameters"


class Ospfv3RouterIdTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A 32-bit, unsigned integer uniquely identifying the router in the Autonomous System. To ensure uniqueness, this may default to the value of one of the router's IPv4 host addresses if IPv4 is configured on the router."
    if mibBuilder.loadTexts:
        reference = "OSPF for IPv6, Appendix C.1, Global Parameters"


class Ospfv3LsIdTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A unique 32-bit identifier of the piece of the routing domain that is being described by a link state advertisement. In contrast to OSPFv2, the Link State ID (LSID) has no addressing semantics."
    if mibBuilder.loadTexts:
        reference = "OSPF Version 2, Section 12.1.4, Link State ID"


class Ospfv3AreaIdTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An OSPFv3 Area Identifier. A value of zero identifies the backbone area."
    if mibBuilder.loadTexts:
        reference = "OSPF for IPv6, Appendix C.3 Router Interface Parameters"


class Ospfv3IfInstIdTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "An OSPFv3 Interface Instance ID."
    if mibBuilder.loadTexts:
        reference = "OSPF for IPv6, Appendix C.3, Router Interface Parameters"


class Ospfv3LsaSequenceTC(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    if mibBuilder.loadTexts:
        description = "The sequence number field is a signed 32-bit integer. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement."
    if mibBuilder.loadTexts:
        reference = "OSPF Version 2, Section 12.1.6, LS sequence number"


class Ospfv3LsaAgeTC(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
        ValueRangeConstraint(32768, 36368),
    )

    if mibBuilder.loadTexts:
        description = "The age of the link state advertisement in seconds. The high-order bit of the LS age field is considered the DoNotAge bit for support of on-demand circuits."
    if mibBuilder.loadTexts:
        reference = "OSPF Version 2, Section 12.1.1, LS age; Extending OSPF to Support Demand Circuits, Section 2.2, The LS age field"


# MIB Managed Objects in the order of their OIDs

_Ospfv3Notifications_ObjectIdentity = ObjectIdentity
ospfv3Notifications = _Ospfv3Notifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 0)
)
_Ospfv3Objects_ObjectIdentity = ObjectIdentity
ospfv3Objects = _Ospfv3Objects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 1)
)
_Ospfv3GeneralGroup_ObjectIdentity = ObjectIdentity
ospfv3GeneralGroup = _Ospfv3GeneralGroup_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 1, 1)
)
_Ospfv3RouterId_Type = Ospfv3RouterIdTC
_Ospfv3RouterId_Object = MibScalar
ospfv3RouterId = _Ospfv3RouterId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 1),
    _Ospfv3RouterId_Type()
)
ospfv3RouterId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3RouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RouterId.setReference("OSPF for IPv6, Appendix C.1, Global Parameters")
if mibBuilder.loadTexts:
    ospfv3RouterId.setDescription("A 32-bit unsigned integer uniquely identifying the router in the Autonomous System. To ensure uniqueness, this may default to the 32-bit unsigned integer representation of one of the router's IPv4 interface addresses (if IPv4 is configured on the router). This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3AdminStatus_Type = Status
_Ospfv3AdminStatus_Object = MibScalar
ospfv3AdminStatus = _Ospfv3AdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 2),
    _Ospfv3AdminStatus_Type()
)
ospfv3AdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3AdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AdminStatus.setDescription("The administrative status of OSPFv3 in the router. The value 'enabled' denotes that the OSPFv3 Process is active on at least one interface; 'disabled' disables it on all interfaces. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")


class _Ospfv3VersionNumber_Type(Integer32):
    """Custom type ospfv3VersionNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            3
        )
    )
    namedValues = NamedValues(
        ("version3", 3)
    )


_Ospfv3VersionNumber_Type.__name__ = "Integer32"
_Ospfv3VersionNumber_Object = MibScalar
ospfv3VersionNumber = _Ospfv3VersionNumber_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 3),
    _Ospfv3VersionNumber_Type()
)
ospfv3VersionNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VersionNumber.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VersionNumber.setDescription("The version number of OSPF for IPv6 is 3.")
_Ospfv3AreaBdrRtrStatus_Type = TruthValue
_Ospfv3AreaBdrRtrStatus_Object = MibScalar
ospfv3AreaBdrRtrStatus = _Ospfv3AreaBdrRtrStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 4),
    _Ospfv3AreaBdrRtrStatus_Type()
)
ospfv3AreaBdrRtrStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaBdrRtrStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaBdrRtrStatus.setReference("OSPF Version 2, Section 3, Splitting the AS into Areas")
if mibBuilder.loadTexts:
    ospfv3AreaBdrRtrStatus.setDescription("A flag to denote whether this router is an area border router. The value of this object is true (1) when the router is an area border router.")
_Ospfv3ASBdrRtrStatus_Type = TruthValue
_Ospfv3ASBdrRtrStatus_Object = MibScalar
ospfv3ASBdrRtrStatus = _Ospfv3ASBdrRtrStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 5),
    _Ospfv3ASBdrRtrStatus_Type()
)
ospfv3ASBdrRtrStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3ASBdrRtrStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3ASBdrRtrStatus.setReference("OSPF Version 2, Section 3.3, Classification of routers")
if mibBuilder.loadTexts:
    ospfv3ASBdrRtrStatus.setDescription("A flag to note whether this router is configured as an Autonomous System border router. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3AsScopeLsaCount_Type = Gauge32
_Ospfv3AsScopeLsaCount_Object = MibScalar
ospfv3AsScopeLsaCount = _Ospfv3AsScopeLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 6),
    _Ospfv3AsScopeLsaCount_Type()
)
ospfv3AsScopeLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsScopeLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsScopeLsaCount.setDescription("The number of AS-scope (e.g., AS-External) link state advertisements in the link state database.")
_Ospfv3AsScopeLsaCksumSum_Type = Unsigned32
_Ospfv3AsScopeLsaCksumSum_Object = MibScalar
ospfv3AsScopeLsaCksumSum = _Ospfv3AsScopeLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 7),
    _Ospfv3AsScopeLsaCksumSum_Type()
)
ospfv3AsScopeLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsScopeLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsScopeLsaCksumSum.setDescription("The 32-bit unsigned sum of the LS checksums of the AS-scoped link state advertisements contained in the link state database. This sum can be used to determine if there has been a change in a router's link state database or to compare the link state database of two routers.")
_Ospfv3OriginateNewLsas_Type = Counter32
_Ospfv3OriginateNewLsas_Object = MibScalar
ospfv3OriginateNewLsas = _Ospfv3OriginateNewLsas_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 8),
    _Ospfv3OriginateNewLsas_Type()
)
ospfv3OriginateNewLsas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3OriginateNewLsas.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3OriginateNewLsas.setDescription("The number of new link state advertisements that have been originated. This number is incremented each time the router originates a new LSA. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")
_Ospfv3RxNewLsas_Type = Counter32
_Ospfv3RxNewLsas_Object = MibScalar
ospfv3RxNewLsas = _Ospfv3RxNewLsas_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 9),
    _Ospfv3RxNewLsas_Type()
)
ospfv3RxNewLsas.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3RxNewLsas.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RxNewLsas.setDescription("The number of link state advertisements received that are determined to be new instantiations. This number does not include newer instantiations of self-originated link state advertisements. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")
_Ospfv3ExtLsaCount_Type = Gauge32
_Ospfv3ExtLsaCount_Object = MibScalar
ospfv3ExtLsaCount = _Ospfv3ExtLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 10),
    _Ospfv3ExtLsaCount_Type()
)
ospfv3ExtLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3ExtLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3ExtLsaCount.setDescription("The number of External (LS type 0x4005) in the link state database.")


class _Ospfv3ExtAreaLsdbLimit_Type(Integer32):
    """Custom type ospfv3ExtAreaLsdbLimit based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_Ospfv3ExtAreaLsdbLimit_Type.__name__ = "Integer32"
_Ospfv3ExtAreaLsdbLimit_Object = MibScalar
ospfv3ExtAreaLsdbLimit = _Ospfv3ExtAreaLsdbLimit_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 11),
    _Ospfv3ExtAreaLsdbLimit_Type()
)
ospfv3ExtAreaLsdbLimit.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3ExtAreaLsdbLimit.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3ExtAreaLsdbLimit.setDescription("The maximum number of non-default AS-external-LSA entries that can be stored in the link state database. If the value is -1, then there is no limit. When the number of non-default AS-external-LSAs in a router's link state database reaches ospfv3ExtAreaLsdbLimit, the router enters Overflow state. The router never holds more than ospfv3ExtAreaLsdbLimit non-default AS-external-LSAs in its database. ospfv3ExtAreaLsdbLimit MUST be set identically in all routers attached to the OSPFv3 backbone and/or any regular OSPFv3 area (i.e., OSPFv3 stub areas and not-so-stubby-areas (NSSAs) are excluded). This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3ExitOverflowInterval_Type = Unsigned32
_Ospfv3ExitOverflowInterval_Object = MibScalar
ospfv3ExitOverflowInterval = _Ospfv3ExitOverflowInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 12),
    _Ospfv3ExitOverflowInterval_Type()
)
ospfv3ExitOverflowInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3ExitOverflowInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3ExitOverflowInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3ExitOverflowInterval.setDescription("The number of seconds that, after entering Overflow state, a router will attempt to leave Overflow state. This allows the router to again originate non-default, AS-External-LSAs. When set to 0, the router will not leave Overflow state until restarted. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3DemandExtensions_Type = TruthValue
_Ospfv3DemandExtensions_Object = MibScalar
ospfv3DemandExtensions = _Ospfv3DemandExtensions_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 13),
    _Ospfv3DemandExtensions_Type()
)
ospfv3DemandExtensions.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3DemandExtensions.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3DemandExtensions.setReference("OSPF Version 2; Extending OSPF to Support Demand Circuits")
if mibBuilder.loadTexts:
    ospfv3DemandExtensions.setDescription("The router's support for demand circuits. The value of this object is true (1) when demand circuits are supported. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")


class _Ospfv3ReferenceBandwidth_Type(Unsigned32):
    """Custom type ospfv3ReferenceBandwidth based on Unsigned32"""
    defaultValue = 100000


_Ospfv3ReferenceBandwidth_Type.__name__ = "Unsigned32"
_Ospfv3ReferenceBandwidth_Object = MibScalar
ospfv3ReferenceBandwidth = _Ospfv3ReferenceBandwidth_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 14),
    _Ospfv3ReferenceBandwidth_Type()
)
ospfv3ReferenceBandwidth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3ReferenceBandwidth.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3ReferenceBandwidth.setUnits("kilobits per second")
if mibBuilder.loadTexts:
    ospfv3ReferenceBandwidth.setReference("OSPF Version 2, Appendix C.3, Router interface parameters")
if mibBuilder.loadTexts:
    ospfv3ReferenceBandwidth.setDescription("Reference bandwidth in kilobits per second for calculating default interface metrics. The default value is 100,000 KBPS (100 MBPS). This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")


class _Ospfv3RestartSupport_Type(Integer32):
    """Custom type ospfv3RestartSupport based on Integer32"""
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


_Ospfv3RestartSupport_Type.__name__ = "Integer32"
_Ospfv3RestartSupport_Object = MibScalar
ospfv3RestartSupport = _Ospfv3RestartSupport_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 15),
    _Ospfv3RestartSupport_Type()
)
ospfv3RestartSupport.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3RestartSupport.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartSupport.setReference("Graceful OSPF Restart, Appendix B.1, Global Parameters (Minimum subset)")
if mibBuilder.loadTexts:
    ospfv3RestartSupport.setDescription("The router's support for OSPF graceful restart. Options include no restart support, only planned restarts, or both planned and unplanned restarts. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")


class _Ospfv3RestartInterval_Type(Ospfv3UpToRefreshIntervalTC):
    """Custom type ospfv3RestartInterval based on Ospfv3UpToRefreshIntervalTC"""
    defaultValue = 120


_Ospfv3RestartInterval_Type.__name__ = "Ospfv3UpToRefreshIntervalTC"
_Ospfv3RestartInterval_Object = MibScalar
ospfv3RestartInterval = _Ospfv3RestartInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 16),
    _Ospfv3RestartInterval_Type()
)
ospfv3RestartInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3RestartInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3RestartInterval.setReference("Graceful OSPF Restart, Appendix B.1, Global Parameters (Minimum subset)")
if mibBuilder.loadTexts:
    ospfv3RestartInterval.setDescription("Configured OSPF graceful restart timeout interval. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")


class _Ospfv3RestartStrictLsaChecking_Type(TruthValue):
    """Custom type ospfv3RestartStrictLsaChecking based on TruthValue"""
    defaultValue = 1


_Ospfv3RestartStrictLsaChecking_Type.__name__ = "TruthValue"
_Ospfv3RestartStrictLsaChecking_Object = MibScalar
ospfv3RestartStrictLsaChecking = _Ospfv3RestartStrictLsaChecking_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 17),
    _Ospfv3RestartStrictLsaChecking_Type()
)
ospfv3RestartStrictLsaChecking.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3RestartStrictLsaChecking.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartStrictLsaChecking.setReference("Graceful OSPF Restart, Appendix B.2, Global Parameters (Optional)")
if mibBuilder.loadTexts:
    ospfv3RestartStrictLsaChecking.setDescription("Indicates if strict LSA checking is enabled for graceful restart. A value of true (1) indicates that strict LSA checking is enabled. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")


class _Ospfv3RestartStatus_Type(Integer32):
    """Custom type ospfv3RestartStatus based on Integer32"""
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


_Ospfv3RestartStatus_Type.__name__ = "Integer32"
_Ospfv3RestartStatus_Object = MibScalar
ospfv3RestartStatus = _Ospfv3RestartStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 18),
    _Ospfv3RestartStatus_Type()
)
ospfv3RestartStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3RestartStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartStatus.setDescription("The current status of OSPF graceful restart capability.")
_Ospfv3RestartAge_Type = Ospfv3UpToRefreshIntervalTC
_Ospfv3RestartAge_Object = MibScalar
ospfv3RestartAge = _Ospfv3RestartAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 19),
    _Ospfv3RestartAge_Type()
)
ospfv3RestartAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3RestartAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3RestartAge.setDescription("Remaining time in the current OSPF graceful restart interval.")


class _Ospfv3RestartExitReason_Type(Integer32):
    """Custom type ospfv3RestartExitReason based on Integer32"""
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


_Ospfv3RestartExitReason_Type.__name__ = "Integer32"
_Ospfv3RestartExitReason_Object = MibScalar
ospfv3RestartExitReason = _Ospfv3RestartExitReason_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 20),
    _Ospfv3RestartExitReason_Type()
)
ospfv3RestartExitReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3RestartExitReason.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartExitReason.setDescription("Describes the outcome of the last attempt at a graceful restart. none: no restart has yet been attempted. inProgress: a restart attempt is currently underway. completed: the last restart completed successfully. timedOut: the last restart timed out. topologyChanged: the last restart was aborted due to a topology change.")
_Ospfv3NotificationEnable_Type = TruthValue
_Ospfv3NotificationEnable_Object = MibScalar
ospfv3NotificationEnable = _Ospfv3NotificationEnable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 21),
    _Ospfv3NotificationEnable_Type()
)
ospfv3NotificationEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3NotificationEnable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NotificationEnable.setDescription("This object provides a coarse level of control over the generation of OSPFv3 notifications. If this object is set to true (1), then it enables the generation of OSPFv3 notifications. If it is set to false (2), these notifications are not generated. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3StubRouterSupport_Type = TruthValue
_Ospfv3StubRouterSupport_Object = MibScalar
ospfv3StubRouterSupport = _Ospfv3StubRouterSupport_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 22),
    _Ospfv3StubRouterSupport_Type()
)
ospfv3StubRouterSupport.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3StubRouterSupport.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3StubRouterSupport.setReference("OSPF Stub Router Advertisement")
if mibBuilder.loadTexts:
    ospfv3StubRouterSupport.setDescription("The router's support for stub router functionality. An object value of true (1) indicates that stub router functionality is supported.")


class _Ospfv3StubRouterAdvertisement_Type(Integer32):
    """Custom type ospfv3StubRouterAdvertisement based on Integer32"""
    defaultValue = 1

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


_Ospfv3StubRouterAdvertisement_Type.__name__ = "Integer32"
_Ospfv3StubRouterAdvertisement_Object = MibScalar
ospfv3StubRouterAdvertisement = _Ospfv3StubRouterAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 23),
    _Ospfv3StubRouterAdvertisement_Type()
)
ospfv3StubRouterAdvertisement.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ospfv3StubRouterAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3StubRouterAdvertisement.setReference("OSPF Stub Router Advertisement, Section 2, Proposed Solution")
if mibBuilder.loadTexts:
    ospfv3StubRouterAdvertisement.setDescription("This object controls the advertisement of stub LSAs by the router. The value doNotAdvertise (1) will result in the advertisement of standard LSAs and is the default value. This object is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3DiscontinuityTime_Type = TimeStamp
_Ospfv3DiscontinuityTime_Object = MibScalar
ospfv3DiscontinuityTime = _Ospfv3DiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 24),
    _Ospfv3DiscontinuityTime_Type()
)
ospfv3DiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3DiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3DiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one of this MIB's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_Ospfv3RestartTime_Type = TimeStamp
_Ospfv3RestartTime_Object = MibScalar
ospfv3RestartTime = _Ospfv3RestartTime_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 1, 25),
    _Ospfv3RestartTime_Type()
)
ospfv3RestartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3RestartTime.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3RestartTime.setDescription("The value of sysUpTime on the most recent occasion at which the ospfv3RestartExitReason was updated.")
_Ospfv3AreaTable_Object = MibTable
ospfv3AreaTable = _Ospfv3AreaTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2)
)
if mibBuilder.loadTexts:
    ospfv3AreaTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaTable.setReference("OSPF Version 2, Section 6, The Area Data Structure")
if mibBuilder.loadTexts:
    ospfv3AreaTable.setDescription("Information describing the configured parameters and cumulative statistics of the router's attached areas. The interfaces and virtual links are configured as part of these areas. Area 0, by definition, is the backbone area.")
_Ospfv3AreaEntry_Object = MibTableRow
ospfv3AreaEntry = _Ospfv3AreaEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1)
)
ospfv3AreaEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3AreaId"),
)
if mibBuilder.loadTexts:
    ospfv3AreaEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaEntry.setDescription("Information describing the configured parameters and cumulative statistics of one of the router's attached areas. The information in this table is persistent, and when written, the entity SHOULD save the a change to non-volatile storage.")
_Ospfv3AreaId_Type = Ospfv3AreaIdTC
_Ospfv3AreaId_Object = MibTableColumn
ospfv3AreaId = _Ospfv3AreaId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 1),
    _Ospfv3AreaId_Type()
)
ospfv3AreaId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaId.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaId.setDescription("A 32-bit unsigned integer uniquely identifying an area. Area ID 0 is used for the OSPFv3 backbone.")


class _Ospfv3AreaImportAsExtern_Type(Integer32):
    """Custom type ospfv3AreaImportAsExtern based on Integer32"""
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


_Ospfv3AreaImportAsExtern_Type.__name__ = "Integer32"
_Ospfv3AreaImportAsExtern_Object = MibTableColumn
ospfv3AreaImportAsExtern = _Ospfv3AreaImportAsExtern_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 2),
    _Ospfv3AreaImportAsExtern_Type()
)
ospfv3AreaImportAsExtern.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaImportAsExtern.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaImportAsExtern.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaImportAsExtern.setDescription("Indicates whether an area is a stub area, NSSA, or standard area. AS-scope LSAs are not imported into stub areas or NSSAs. NSSAs import AS-External data as NSSA LSAs that have Area-scope.")
_Ospfv3AreaSpfRuns_Type = Counter32
_Ospfv3AreaSpfRuns_Object = MibTableColumn
ospfv3AreaSpfRuns = _Ospfv3AreaSpfRuns_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 3),
    _Ospfv3AreaSpfRuns_Type()
)
ospfv3AreaSpfRuns.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaSpfRuns.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaSpfRuns.setDescription("The number of times that the intra-area route table has been calculated using this area's link state database. This is typically done using Dijkstra's algorithm. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")


class _Ospfv3AreaBdrRtrCount_Type(Gauge32):
    """Custom type ospfv3AreaBdrRtrCount based on Gauge32"""
    defaultValue = 0


_Ospfv3AreaBdrRtrCount_Type.__name__ = "Gauge32"
_Ospfv3AreaBdrRtrCount_Object = MibTableColumn
ospfv3AreaBdrRtrCount = _Ospfv3AreaBdrRtrCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 4),
    _Ospfv3AreaBdrRtrCount_Type()
)
ospfv3AreaBdrRtrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaBdrRtrCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaBdrRtrCount.setDescription("The total number of area border routers reachable within this area. This is initially zero, and is calculated in each Shortest Path First (SPF) pass.")


class _Ospfv3AreaAsBdrRtrCount_Type(Gauge32):
    """Custom type ospfv3AreaAsBdrRtrCount based on Gauge32"""
    defaultValue = 0


_Ospfv3AreaAsBdrRtrCount_Type.__name__ = "Gauge32"
_Ospfv3AreaAsBdrRtrCount_Object = MibTableColumn
ospfv3AreaAsBdrRtrCount = _Ospfv3AreaAsBdrRtrCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 5),
    _Ospfv3AreaAsBdrRtrCount_Type()
)
ospfv3AreaAsBdrRtrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaAsBdrRtrCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAsBdrRtrCount.setDescription("The total number of Autonomous System border routers reachable within this area. This is initially zero, and is calculated in each SPF pass.")


class _Ospfv3AreaScopeLsaCount_Type(Gauge32):
    """Custom type ospfv3AreaScopeLsaCount based on Gauge32"""
    defaultValue = 0


_Ospfv3AreaScopeLsaCount_Type.__name__ = "Gauge32"
_Ospfv3AreaScopeLsaCount_Object = MibTableColumn
ospfv3AreaScopeLsaCount = _Ospfv3AreaScopeLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 6),
    _Ospfv3AreaScopeLsaCount_Type()
)
ospfv3AreaScopeLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaScopeLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaScopeLsaCount.setDescription("The total number of Area-scope link state advertisements in this area's link state database.")
_Ospfv3AreaScopeLsaCksumSum_Type = Unsigned32
_Ospfv3AreaScopeLsaCksumSum_Object = MibTableColumn
ospfv3AreaScopeLsaCksumSum = _Ospfv3AreaScopeLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 7),
    _Ospfv3AreaScopeLsaCksumSum_Type()
)
ospfv3AreaScopeLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaScopeLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaScopeLsaCksumSum.setDescription("The 32-bit unsigned sum of the Area-scope link state advertisements' LS checksums contained in this area's link state database. The sum can be used to determine if there has been a change in a router's link state database or to compare the link state database of two routers.")


class _Ospfv3AreaSummary_Type(Integer32):
    """Custom type ospfv3AreaSummary based on Integer32"""
    defaultValue = 2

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


_Ospfv3AreaSummary_Type.__name__ = "Integer32"
_Ospfv3AreaSummary_Object = MibTableColumn
ospfv3AreaSummary = _Ospfv3AreaSummary_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 8),
    _Ospfv3AreaSummary_Type()
)
ospfv3AreaSummary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaSummary.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaSummary.setDescription("The variable ospfv3AreaSummary controls the import of Inter-Area LSAs into stub and NSSA areas. It has no effect on other areas. If it is noAreaSummary, the router will neither originate nor propagate Inter-Area LSAs into the stub or NSSA area. It will only advertise a default route. If it is sendAreaSummary, the router will both summarize and propagate Inter-Area LSAs.")
_Ospfv3AreaRowStatus_Type = RowStatus
_Ospfv3AreaRowStatus_Object = MibTableColumn
ospfv3AreaRowStatus = _Ospfv3AreaRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 9),
    _Ospfv3AreaRowStatus_Type()
)
ospfv3AreaRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaRowStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")
_Ospfv3AreaStubMetric_Type = BigMetric
_Ospfv3AreaStubMetric_Object = MibTableColumn
ospfv3AreaStubMetric = _Ospfv3AreaStubMetric_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 10),
    _Ospfv3AreaStubMetric_Type()
)
ospfv3AreaStubMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaStubMetric.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaStubMetric.setDescription("The metric value advertised for the default route into stub and NSSA areas. By default, this equals the least metric among the interfaces to other areas.")


class _Ospfv3AreaNssaTranslatorRole_Type(Integer32):
    """Custom type ospfv3AreaNssaTranslatorRole based on Integer32"""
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


_Ospfv3AreaNssaTranslatorRole_Type.__name__ = "Integer32"
_Ospfv3AreaNssaTranslatorRole_Object = MibTableColumn
ospfv3AreaNssaTranslatorRole = _Ospfv3AreaNssaTranslatorRole_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 11),
    _Ospfv3AreaNssaTranslatorRole_Type()
)
ospfv3AreaNssaTranslatorRole.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorRole.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorRole.setDescription("Indicates an NSSA border router's policy to perform NSSA translation of NSSA-LSAs into AS-External-LSAs.")


class _Ospfv3AreaNssaTranslatorState_Type(Integer32):
    """Custom type ospfv3AreaNssaTranslatorState based on Integer32"""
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


_Ospfv3AreaNssaTranslatorState_Type.__name__ = "Integer32"
_Ospfv3AreaNssaTranslatorState_Object = MibTableColumn
ospfv3AreaNssaTranslatorState = _Ospfv3AreaNssaTranslatorState_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 12),
    _Ospfv3AreaNssaTranslatorState_Type()
)
ospfv3AreaNssaTranslatorState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorState.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorState.setDescription("Indicates if and how an NSSA border router is performing NSSA translation of NSSA-LSAs into AS-External-LSAs. When this object is set to 'enabled', the NSSA border router's ospfv3AreaNssaTranslatorRole has been set to 'always'. When this object is set to 'elected', a candidate NSSA border router is translating NSSA-LSAs into AS-External-LSAs. When this object is set to 'disabled', a candidate NSSA Border router is NOT translating NSSA-LSAs into AS-External-LSAs.")


class _Ospfv3AreaNssaTranslatorStabInterval_Type(Unsigned32):
    """Custom type ospfv3AreaNssaTranslatorStabInterval based on Unsigned32"""
    defaultValue = 40


_Ospfv3AreaNssaTranslatorStabInterval_Type.__name__ = "Unsigned32"
_Ospfv3AreaNssaTranslatorStabInterval_Object = MibTableColumn
ospfv3AreaNssaTranslatorStabInterval = _Ospfv3AreaNssaTranslatorStabInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 13),
    _Ospfv3AreaNssaTranslatorStabInterval_Type()
)
ospfv3AreaNssaTranslatorStabInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorStabInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorStabInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorStabInterval.setDescription("The stability interval defined as the number of seconds after an elected translator determines its services are no longer required that it should continue to perform its translation duties.")
_Ospfv3AreaNssaTranslatorEvents_Type = Counter32
_Ospfv3AreaNssaTranslatorEvents_Object = MibTableColumn
ospfv3AreaNssaTranslatorEvents = _Ospfv3AreaNssaTranslatorEvents_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 14),
    _Ospfv3AreaNssaTranslatorEvents_Type()
)
ospfv3AreaNssaTranslatorEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaNssaTranslatorEvents.setDescription("Indicates the number of Translator state changes that have occurred since the last start-up of the OSPFv3 routing process. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")


class _Ospfv3AreaStubMetricType_Type(Integer32):
    """Custom type ospfv3AreaStubMetricType based on Integer32"""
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
        *(("ospfv3Metric", 1),
          ("comparableCost", 2),
          ("nonComparable", 3))
    )


_Ospfv3AreaStubMetricType_Type.__name__ = "Integer32"
_Ospfv3AreaStubMetricType_Object = MibTableColumn
ospfv3AreaStubMetricType = _Ospfv3AreaStubMetricType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 15),
    _Ospfv3AreaStubMetricType_Type()
)
ospfv3AreaStubMetricType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaStubMetricType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaStubMetricType.setDescription("This variable assigns the type of metric advertised as a default route.")


class _Ospfv3AreaTEEnabled_Type(TruthValue):
    """Custom type ospfv3AreaTEEnabled based on TruthValue"""
    defaultValue = 2


_Ospfv3AreaTEEnabled_Type.__name__ = "TruthValue"
_Ospfv3AreaTEEnabled_Object = MibTableColumn
ospfv3AreaTEEnabled = _Ospfv3AreaTEEnabled_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 2, 1, 16),
    _Ospfv3AreaTEEnabled_Type()
)
ospfv3AreaTEEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaTEEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaTEEnabled.setDescription("Indicates whether or not traffic engineering is enabled in the area. The object is set to the value true (1) to enable traffic engineering. Traffic engineering is disabled by default.")
_Ospfv3AsLsdbTable_Object = MibTable
ospfv3AsLsdbTable = _Ospfv3AsLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3)
)
if mibBuilder.loadTexts:
    ospfv3AsLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbTable.setDescription("The OSPFv3 Process's AS-scope link state database (LSDB). The LSDB contains the AS-scope link state advertisements from throughout the areas that the device is attached to.")
_Ospfv3AsLsdbEntry_Object = MibTableRow
ospfv3AsLsdbEntry = _Ospfv3AsLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1)
)
ospfv3AsLsdbEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3AsLsdbType"),
    (0, "OSPFV3-MIB", "ospfv3AsLsdbRouterId"),
    (0, "OSPFV3-MIB", "ospfv3AsLsdbLsid"),
)
if mibBuilder.loadTexts:
    ospfv3AsLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbEntry.setDescription("A single AS-scope link state advertisement.")


class _Ospfv3AsLsdbType_Type(Unsigned32):
    """Custom type ospfv3AsLsdbType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Ospfv3AsLsdbType_Type.__name__ = "Unsigned32"
_Ospfv3AsLsdbType_Object = MibTableColumn
ospfv3AsLsdbType = _Ospfv3AsLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 1),
    _Ospfv3AsLsdbType_Type()
)
ospfv3AsLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AsLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format. AS-scope LSAs not recognized by the router may be stored in the database.")
_Ospfv3AsLsdbRouterId_Type = Ospfv3RouterIdTC
_Ospfv3AsLsdbRouterId_Object = MibTableColumn
ospfv3AsLsdbRouterId = _Ospfv3AsLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 2),
    _Ospfv3AsLsdbRouterId_Type()
)
ospfv3AsLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AsLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbRouterId.setReference("OSPF Version 2, Appendix C.1, Global parameters")
if mibBuilder.loadTexts:
    ospfv3AsLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_Ospfv3AsLsdbLsid_Type = Ospfv3LsIdTC
_Ospfv3AsLsdbLsid_Object = MibTableColumn
ospfv3AsLsdbLsid = _Ospfv3AsLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 3),
    _Ospfv3AsLsdbLsid_Type()
)
ospfv3AsLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AsLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbLsid.setDescription("The Link State ID is an LS type-specific field containing a unique identifier; it identifies the piece of the routing domain that is being described by the advertisement. In contrast to OSPFv2, the LSID has no addressing semantics.")
_Ospfv3AsLsdbSequence_Type = Ospfv3LsaSequenceTC
_Ospfv3AsLsdbSequence_Object = MibTableColumn
ospfv3AsLsdbSequence = _Ospfv3AsLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 4),
    _Ospfv3AsLsdbSequence_Type()
)
ospfv3AsLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbSequence.setReference("OSPF Version 2, Section 12.1.6, LS sequence number")
if mibBuilder.loadTexts:
    ospfv3AsLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_Ospfv3AsLsdbAge_Type = Ospfv3LsaAgeTC
_Ospfv3AsLsdbAge_Object = MibTableColumn
ospfv3AsLsdbAge = _Ospfv3AsLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 5),
    _Ospfv3AsLsdbAge_Type()
)
ospfv3AsLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3AsLsdbAge.setReference("OSPF Version 2, Section 12.1.1, LS age; Extending OSPF to Support Demand Circuits, Section 2.2, The LS age field.")
if mibBuilder.loadTexts:
    ospfv3AsLsdbAge.setDescription("This field is the age of the link state advertisement in seconds. The high-order bit of the LS age field is considered the DoNotAge bit for support of on-demand circuits.")
_Ospfv3AsLsdbChecksum_Type = Integer32
_Ospfv3AsLsdbChecksum_Object = MibTableColumn
ospfv3AsLsdbChecksum = _Ospfv3AsLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 6),
    _Ospfv3AsLsdbChecksum_Type()
)
ospfv3AsLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7, LS checksum")
if mibBuilder.loadTexts:
    ospfv3AsLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _Ospfv3AsLsdbAdvertisement_Type(OctetString):
    """Custom type ospfv3AsLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_Ospfv3AsLsdbAdvertisement_Type.__name__ = "OctetString"
_Ospfv3AsLsdbAdvertisement_Object = MibTableColumn
ospfv3AsLsdbAdvertisement = _Ospfv3AsLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 7),
    _Ospfv3AsLsdbAdvertisement_Type()
)
ospfv3AsLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_Ospfv3AsLsdbTypeKnown_Type = TruthValue
_Ospfv3AsLsdbTypeKnown_Object = MibTableColumn
ospfv3AsLsdbTypeKnown = _Ospfv3AsLsdbTypeKnown_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 3, 1, 8),
    _Ospfv3AsLsdbTypeKnown_Type()
)
ospfv3AsLsdbTypeKnown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AsLsdbTypeKnown.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbTypeKnown.setDescription("The value true (1) indicates that the LSA type is recognized by this router.")
_Ospfv3AreaLsdbTable_Object = MibTable
ospfv3AreaLsdbTable = _Ospfv3AreaLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4)
)
if mibBuilder.loadTexts:
    ospfv3AreaLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbTable.setDescription("The OSPFv3 Process's Area-scope LSDB. The LSDB contains the Area-scope link state advertisements from throughout the area that the device is attached to.")
_Ospfv3AreaLsdbEntry_Object = MibTableRow
ospfv3AreaLsdbEntry = _Ospfv3AreaLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1)
)
ospfv3AreaLsdbEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3AreaLsdbAreaId"),
    (0, "OSPFV3-MIB", "ospfv3AreaLsdbType"),
    (0, "OSPFV3-MIB", "ospfv3AreaLsdbRouterId"),
    (0, "OSPFV3-MIB", "ospfv3AreaLsdbLsid"),
)
if mibBuilder.loadTexts:
    ospfv3AreaLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbEntry.setDescription("A single Area-scope link state advertisement.")
_Ospfv3AreaLsdbAreaId_Type = Ospfv3AreaIdTC
_Ospfv3AreaLsdbAreaId_Object = MibTableColumn
ospfv3AreaLsdbAreaId = _Ospfv3AreaLsdbAreaId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 1),
    _Ospfv3AreaLsdbAreaId_Type()
)
ospfv3AreaLsdbAreaId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAreaId.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAreaId.setDescription("The 32-bit identifier of the Area from which the LSA was received.")


class _Ospfv3AreaLsdbType_Type(Unsigned32):
    """Custom type ospfv3AreaLsdbType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Ospfv3AreaLsdbType_Type.__name__ = "Unsigned32"
_Ospfv3AreaLsdbType_Object = MibTableColumn
ospfv3AreaLsdbType = _Ospfv3AreaLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 2),
    _Ospfv3AreaLsdbType_Type()
)
ospfv3AreaLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format. Area-scope LSAs unrecognized by the router are also stored in this database.")
_Ospfv3AreaLsdbRouterId_Type = Ospfv3RouterIdTC
_Ospfv3AreaLsdbRouterId_Object = MibTableColumn
ospfv3AreaLsdbRouterId = _Ospfv3AreaLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 3),
    _Ospfv3AreaLsdbRouterId_Type()
)
ospfv3AreaLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbRouterId.setReference("OSPF Version 2, Appendix C.1, Global parameters")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_Ospfv3AreaLsdbLsid_Type = Ospfv3LsIdTC
_Ospfv3AreaLsdbLsid_Object = MibTableColumn
ospfv3AreaLsdbLsid = _Ospfv3AreaLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 4),
    _Ospfv3AreaLsdbLsid_Type()
)
ospfv3AreaLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbLsid.setDescription("The Link State ID is an LS type-specific field containing a unique identifier; it identifies the piece of the routing domain that is being described by the advertisement. In contrast to OSPFv2, the LSID has no addressing semantics.")
_Ospfv3AreaLsdbSequence_Type = Ospfv3LsaSequenceTC
_Ospfv3AreaLsdbSequence_Object = MibTableColumn
ospfv3AreaLsdbSequence = _Ospfv3AreaLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 5),
    _Ospfv3AreaLsdbSequence_Type()
)
ospfv3AreaLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbSequence.setReference("OSPF Version 2, Section 12.1.6, LS sequence number")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_Ospfv3AreaLsdbAge_Type = Ospfv3LsaAgeTC
_Ospfv3AreaLsdbAge_Object = MibTableColumn
ospfv3AreaLsdbAge = _Ospfv3AreaLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 6),
    _Ospfv3AreaLsdbAge_Type()
)
ospfv3AreaLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAge.setReference("OSPF Version 2, Section 12.1.1, LS age; Extending OSPF to Support Demand Circuits, Section 2.2, The LS age field.")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAge.setDescription("This field is the age of the link state advertisement in seconds. The high-order bit of the LS age field is considered the DoNotAge bit for support of on-demand circuits.")
_Ospfv3AreaLsdbChecksum_Type = Integer32
_Ospfv3AreaLsdbChecksum_Object = MibTableColumn
ospfv3AreaLsdbChecksum = _Ospfv3AreaLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 7),
    _Ospfv3AreaLsdbChecksum_Type()
)
ospfv3AreaLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7, LS checksum")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _Ospfv3AreaLsdbAdvertisement_Type(OctetString):
    """Custom type ospfv3AreaLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_Ospfv3AreaLsdbAdvertisement_Type.__name__ = "OctetString"
_Ospfv3AreaLsdbAdvertisement_Object = MibTableColumn
ospfv3AreaLsdbAdvertisement = _Ospfv3AreaLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 8),
    _Ospfv3AreaLsdbAdvertisement_Type()
)
ospfv3AreaLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_Ospfv3AreaLsdbTypeKnown_Type = TruthValue
_Ospfv3AreaLsdbTypeKnown_Object = MibTableColumn
ospfv3AreaLsdbTypeKnown = _Ospfv3AreaLsdbTypeKnown_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 4, 1, 9),
    _Ospfv3AreaLsdbTypeKnown_Type()
)
ospfv3AreaLsdbTypeKnown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbTypeKnown.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbTypeKnown.setDescription("The value true (1) indicates that the LSA type is recognized by this router.")
_Ospfv3LinkLsdbTable_Object = MibTable
ospfv3LinkLsdbTable = _Ospfv3LinkLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5)
)
if mibBuilder.loadTexts:
    ospfv3LinkLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbTable.setDescription("The OSPFv3 Process's Link-scope LSDB for non-virtual interfaces. The LSDB contains the Link-scope link state advertisements from the interfaces that the device is attached to.")
_Ospfv3LinkLsdbEntry_Object = MibTableRow
ospfv3LinkLsdbEntry = _Ospfv3LinkLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1)
)
ospfv3LinkLsdbEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3LinkLsdbIfIndex"),
    (0, "OSPFV3-MIB", "ospfv3LinkLsdbIfInstId"),
    (0, "OSPFV3-MIB", "ospfv3LinkLsdbType"),
    (0, "OSPFV3-MIB", "ospfv3LinkLsdbRouterId"),
    (0, "OSPFV3-MIB", "ospfv3LinkLsdbLsid"),
)
if mibBuilder.loadTexts:
    ospfv3LinkLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbEntry.setDescription("A single Link-scope link state advertisement.")
_Ospfv3LinkLsdbIfIndex_Type = InterfaceIndex
_Ospfv3LinkLsdbIfIndex_Object = MibTableColumn
ospfv3LinkLsdbIfIndex = _Ospfv3LinkLsdbIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 1),
    _Ospfv3LinkLsdbIfIndex_Type()
)
ospfv3LinkLsdbIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbIfIndex.setDescription("The identifier of the link from which the LSA was received.")
_Ospfv3LinkLsdbIfInstId_Type = Ospfv3IfInstIdTC
_Ospfv3LinkLsdbIfInstId_Object = MibTableColumn
ospfv3LinkLsdbIfInstId = _Ospfv3LinkLsdbIfInstId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 2),
    _Ospfv3LinkLsdbIfInstId_Type()
)
ospfv3LinkLsdbIfInstId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbIfInstId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbIfInstId.setDescription("The identifier of the interface instance from which the LSA was received.")


class _Ospfv3LinkLsdbType_Type(Unsigned32):
    """Custom type ospfv3LinkLsdbType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Ospfv3LinkLsdbType_Type.__name__ = "Unsigned32"
_Ospfv3LinkLsdbType_Object = MibTableColumn
ospfv3LinkLsdbType = _Ospfv3LinkLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 3),
    _Ospfv3LinkLsdbType_Type()
)
ospfv3LinkLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format. Link-scope LSAs unrecognized by the router are also stored in this database.")
_Ospfv3LinkLsdbRouterId_Type = Ospfv3RouterIdTC
_Ospfv3LinkLsdbRouterId_Object = MibTableColumn
ospfv3LinkLsdbRouterId = _Ospfv3LinkLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 4),
    _Ospfv3LinkLsdbRouterId_Type()
)
ospfv3LinkLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbRouterId.setReference("OSPF Version 2, Appendix C.1, Global parameters")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_Ospfv3LinkLsdbLsid_Type = Ospfv3LsIdTC
_Ospfv3LinkLsdbLsid_Object = MibTableColumn
ospfv3LinkLsdbLsid = _Ospfv3LinkLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 5),
    _Ospfv3LinkLsdbLsid_Type()
)
ospfv3LinkLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbLsid.setDescription("The Link State ID is an LS type-specific field containing a unique identifier; it identifies the piece of the routing domain that is being described by the advertisement. In contrast to OSPFv2, the LSID has no addressing semantics. However, in OSPFv3 the Link State ID always contains the flooding scope of the LSA.")
_Ospfv3LinkLsdbSequence_Type = Ospfv3LsaSequenceTC
_Ospfv3LinkLsdbSequence_Object = MibTableColumn
ospfv3LinkLsdbSequence = _Ospfv3LinkLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 6),
    _Ospfv3LinkLsdbSequence_Type()
)
ospfv3LinkLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbSequence.setReference("OSPF Version 2, Section 12.1.6, LS sequence number")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_Ospfv3LinkLsdbAge_Type = Ospfv3LsaAgeTC
_Ospfv3LinkLsdbAge_Object = MibTableColumn
ospfv3LinkLsdbAge = _Ospfv3LinkLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 7),
    _Ospfv3LinkLsdbAge_Type()
)
ospfv3LinkLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbAge.setReference("OSPF Version 2, Section 12.1.1, LS age; Extending OSPF to Support Demand Circuits, Section 2.2, The LS age field.")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbAge.setDescription("This field is the age of the link state advertisement in seconds. The high-order bit of the LS age field is considered the DoNotAge bit for support of on-demand circuits.")
_Ospfv3LinkLsdbChecksum_Type = Integer32
_Ospfv3LinkLsdbChecksum_Object = MibTableColumn
ospfv3LinkLsdbChecksum = _Ospfv3LinkLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 8),
    _Ospfv3LinkLsdbChecksum_Type()
)
ospfv3LinkLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7, LS checksum")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _Ospfv3LinkLsdbAdvertisement_Type(OctetString):
    """Custom type ospfv3LinkLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_Ospfv3LinkLsdbAdvertisement_Type.__name__ = "OctetString"
_Ospfv3LinkLsdbAdvertisement_Object = MibTableColumn
ospfv3LinkLsdbAdvertisement = _Ospfv3LinkLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 9),
    _Ospfv3LinkLsdbAdvertisement_Type()
)
ospfv3LinkLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_Ospfv3LinkLsdbTypeKnown_Type = TruthValue
_Ospfv3LinkLsdbTypeKnown_Object = MibTableColumn
ospfv3LinkLsdbTypeKnown = _Ospfv3LinkLsdbTypeKnown_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 5, 1, 10),
    _Ospfv3LinkLsdbTypeKnown_Type()
)
ospfv3LinkLsdbTypeKnown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbTypeKnown.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbTypeKnown.setDescription("The value true (1) indicates that the LSA type is recognized by this router.")
_Ospfv3HostTable_Object = MibTable
ospfv3HostTable = _Ospfv3HostTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6)
)
if mibBuilder.loadTexts:
    ospfv3HostTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostTable.setReference("OSPF Version 2, Appendix C.7, Host route parameters")
if mibBuilder.loadTexts:
    ospfv3HostTable.setDescription("The Host/Metric Table indicates what hosts are directly attached to the router and their corresponding metrics.")
_Ospfv3HostEntry_Object = MibTableRow
ospfv3HostEntry = _Ospfv3HostEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6, 1)
)
ospfv3HostEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3HostAddressType"),
    (0, "OSPFV3-MIB", "ospfv3HostAddress"),
)
if mibBuilder.loadTexts:
    ospfv3HostEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostEntry.setDescription("A metric to be advertised when a given host is reachable. The information in this table is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3HostAddressType_Type = InetAddressType
_Ospfv3HostAddressType_Object = MibTableColumn
ospfv3HostAddressType = _Ospfv3HostAddressType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6, 1, 1),
    _Ospfv3HostAddressType_Type()
)
ospfv3HostAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3HostAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostAddressType.setReference("OSPF Version 2, Appendix C.7, Host route parameters")
if mibBuilder.loadTexts:
    ospfv3HostAddressType.setDescription("The address type of ospfv3HostAddress. Only IPv6 global address type is expected.")
_Ospfv3HostAddress_Type = InetAddress
_Ospfv3HostAddress_Object = MibTableColumn
ospfv3HostAddress = _Ospfv3HostAddress_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6, 1, 2),
    _Ospfv3HostAddress_Type()
)
ospfv3HostAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3HostAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostAddress.setReference("OSPF Version 2, Appendix C.7, Host route parameters")
if mibBuilder.loadTexts:
    ospfv3HostAddress.setDescription("The IPv6 address of the host. Must be an IPv6 global address.")
_Ospfv3HostMetric_Type = Metric
_Ospfv3HostMetric_Object = MibTableColumn
ospfv3HostMetric = _Ospfv3HostMetric_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6, 1, 3),
    _Ospfv3HostMetric_Type()
)
ospfv3HostMetric.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3HostMetric.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostMetric.setReference("OSPF Version 2, Appendix C.7, Host route parameters")
if mibBuilder.loadTexts:
    ospfv3HostMetric.setDescription("The metric to be advertised.")
_Ospfv3HostRowStatus_Type = RowStatus
_Ospfv3HostRowStatus_Object = MibTableColumn
ospfv3HostRowStatus = _Ospfv3HostRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6, 1, 4),
    _Ospfv3HostRowStatus_Type()
)
ospfv3HostRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3HostRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostRowStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")
_Ospfv3HostAreaID_Type = Ospfv3AreaIdTC
_Ospfv3HostAreaID_Object = MibTableColumn
ospfv3HostAreaID = _Ospfv3HostAreaID_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 6, 1, 5),
    _Ospfv3HostAreaID_Type()
)
ospfv3HostAreaID.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3HostAreaID.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostAreaID.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3HostAreaID.setDescription("The Area the host entry is to be found within. By default, the area for the subsuming OSPFv3 interface, or Area 0 if there is no subsuming interface.")
_Ospfv3IfTable_Object = MibTable
ospfv3IfTable = _Ospfv3IfTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7)
)
if mibBuilder.loadTexts:
    ospfv3IfTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfTable.setReference("OSPF for IPv6, Appendix C.3, Router Interface Parameters")
if mibBuilder.loadTexts:
    ospfv3IfTable.setDescription("The OSPFv3 Interface Table describes the interfaces from the viewpoint of OSPFv3.")
_Ospfv3IfEntry_Object = MibTableRow
ospfv3IfEntry = _Ospfv3IfEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1)
)
ospfv3IfEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3IfIndex"),
    (0, "OSPFV3-MIB", "ospfv3IfInstId"),
)
if mibBuilder.loadTexts:
    ospfv3IfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfEntry.setDescription("The OSPFv3 Interface Entry describes one interface from the viewpoint of OSPFv3. The information in this table is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3IfIndex_Type = InterfaceIndex
_Ospfv3IfIndex_Object = MibTableColumn
ospfv3IfIndex = _Ospfv3IfIndex_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 1),
    _Ospfv3IfIndex_Type()
)
ospfv3IfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3IfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfIndex.setDescription("The interface index of this OSPFv3 interface. It corresponds to the interface index of the IPv6 interface on which OSPFv3 is configured.")
_Ospfv3IfInstId_Type = Ospfv3IfInstIdTC
_Ospfv3IfInstId_Object = MibTableColumn
ospfv3IfInstId = _Ospfv3IfInstId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 2),
    _Ospfv3IfInstId_Type()
)
ospfv3IfInstId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3IfInstId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfInstId.setDescription("Enables multiple interface instances of OSPFv3 to be run over a single link. Each interface instance would be assigned a separate ID. This ID has local link significance only.")


class _Ospfv3IfAreaId_Type(Ospfv3AreaIdTC):
    """Custom type ospfv3IfAreaId based on Ospfv3AreaIdTC"""
    defaultValue = 0


_Ospfv3IfAreaId_Type.__name__ = "Ospfv3AreaIdTC"
_Ospfv3IfAreaId_Object = MibTableColumn
ospfv3IfAreaId = _Ospfv3IfAreaId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 3),
    _Ospfv3IfAreaId_Type()
)
ospfv3IfAreaId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfAreaId.setDescription("A 32-bit integer uniquely identifying the area to which the interface connects. Area ID 0 is used for the OSPFv3 backbone.")


class _Ospfv3IfType_Type(Integer32):
    """Custom type ospfv3IfType based on Integer32"""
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


_Ospfv3IfType_Type.__name__ = "Integer32"
_Ospfv3IfType_Object = MibTableColumn
ospfv3IfType = _Ospfv3IfType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 4),
    _Ospfv3IfType_Type()
)
ospfv3IfType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfType.setDescription("The OSPFv3 interface type.")


class _Ospfv3IfAdminStatus_Type(Status):
    """Custom type ospfv3IfAdminStatus based on Status"""
    defaultValue = 1


_Ospfv3IfAdminStatus_Type.__name__ = "Status"
_Ospfv3IfAdminStatus_Object = MibTableColumn
ospfv3IfAdminStatus = _Ospfv3IfAdminStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 5),
    _Ospfv3IfAdminStatus_Type()
)
ospfv3IfAdminStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfAdminStatus.setDescription("The OSPFv3 interface's administrative status. The value formed on the interface; the interface will be advertised as an internal route to some area. The value 'disabled' denotes that the interface is external to OSPFv3. Note that a value of 'disabled' for the object ospfv3AdminStatus will override a value of 'enabled' for the interface.")


class _Ospfv3IfRtrPriority_Type(DesignatedRouterPriority):
    """Custom type ospfv3IfRtrPriority based on DesignatedRouterPriority"""
    defaultValue = 1


_Ospfv3IfRtrPriority_Type.__name__ = "DesignatedRouterPriority"
_Ospfv3IfRtrPriority_Object = MibTableColumn
ospfv3IfRtrPriority = _Ospfv3IfRtrPriority_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 6),
    _Ospfv3IfRtrPriority_Type()
)
ospfv3IfRtrPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfRtrPriority.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfRtrPriority.setDescription("The priority of this interface. Used in multi-access networks, this field is used in the designated-router election algorithm. The value 0 signifies that the router is not eligible to become the Designated Router on this particular network. In the event of a tie in this value, routers will use their Router ID as a tie breaker.")


class _Ospfv3IfTransitDelay_Type(Ospfv3UpToRefreshIntervalTC):
    """Custom type ospfv3IfTransitDelay based on Ospfv3UpToRefreshIntervalTC"""
    defaultValue = 1


_Ospfv3IfTransitDelay_Type.__name__ = "Ospfv3UpToRefreshIntervalTC"
_Ospfv3IfTransitDelay_Object = MibTableColumn
ospfv3IfTransitDelay = _Ospfv3IfTransitDelay_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 7),
    _Ospfv3IfTransitDelay_Type()
)
ospfv3IfTransitDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfTransitDelay.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfTransitDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3IfTransitDelay.setReference("OSPF for IPv6, Appendix C.3, Router Interface Parameters.")
if mibBuilder.loadTexts:
    ospfv3IfTransitDelay.setDescription("The estimated number of seconds it takes to transmit a Link State Update packet over this interface. LSAs contained in the update packet must have their age incremented by this amount before transmission. This value should take into account the transmission and propagation delays of the interface.")


class _Ospfv3IfRetransInterval_Type(Ospfv3UpToRefreshIntervalTC):
    """Custom type ospfv3IfRetransInterval based on Ospfv3UpToRefreshIntervalTC"""
    defaultValue = 5


_Ospfv3IfRetransInterval_Type.__name__ = "Ospfv3UpToRefreshIntervalTC"
_Ospfv3IfRetransInterval_Object = MibTableColumn
ospfv3IfRetransInterval = _Ospfv3IfRetransInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 8),
    _Ospfv3IfRetransInterval_Type()
)
ospfv3IfRetransInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfRetransInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfRetransInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3IfRetransInterval.setDescription("The number of seconds between link state advertisement retransmissions for adjacencies belonging to this interface. This value is also used when retransmitting database description and Link State Request packets.")


class _Ospfv3IfHelloInterval_Type(HelloRange):
    """Custom type ospfv3IfHelloInterval based on HelloRange"""
    defaultValue = 10


_Ospfv3IfHelloInterval_Type.__name__ = "HelloRange"
_Ospfv3IfHelloInterval_Object = MibTableColumn
ospfv3IfHelloInterval = _Ospfv3IfHelloInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 9),
    _Ospfv3IfHelloInterval_Type()
)
ospfv3IfHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3IfHelloInterval.setDescription("The length of time, in seconds, between the Hello packets that the router sends on the interface. This value must be the same for all routers attached to a common network.")


class _Ospfv3IfRtrDeadInterval_Type(Ospfv3DeadIntervalRangeTC):
    """Custom type ospfv3IfRtrDeadInterval based on Ospfv3DeadIntervalRangeTC"""
    defaultValue = 40


_Ospfv3IfRtrDeadInterval_Type.__name__ = "Ospfv3DeadIntervalRangeTC"
_Ospfv3IfRtrDeadInterval_Object = MibTableColumn
ospfv3IfRtrDeadInterval = _Ospfv3IfRtrDeadInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 10),
    _Ospfv3IfRtrDeadInterval_Type()
)
ospfv3IfRtrDeadInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfRtrDeadInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfRtrDeadInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3IfRtrDeadInterval.setDescription("The number of seconds that a router's Hello packets have not been seen before its neighbors declare the router down on the interface. This should be some multiple of the Hello interval. This value must be the same for all routers attached to a common network.")


class _Ospfv3IfPollInterval_Type(Unsigned32):
    """Custom type ospfv3IfPollInterval based on Unsigned32"""
    defaultValue = 120


_Ospfv3IfPollInterval_Type.__name__ = "Unsigned32"
_Ospfv3IfPollInterval_Object = MibTableColumn
ospfv3IfPollInterval = _Ospfv3IfPollInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 11),
    _Ospfv3IfPollInterval_Type()
)
ospfv3IfPollInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfPollInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfPollInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3IfPollInterval.setDescription("The larger time interval, in seconds, between the Hello packets sent to an inactive, non-broadcast multi-access neighbor.")


class _Ospfv3IfState_Type(Integer32):
    """Custom type ospfv3IfState based on Integer32"""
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
          ("loopback", 2),
          ("waiting", 3),
          ("pointToPoint", 4),
          ("designatedRouter", 5),
          ("backupDesignatedRouter", 6),
          ("otherDesignatedRouter", 7),
          ("standby", 8))
    )


_Ospfv3IfState_Type.__name__ = "Integer32"
_Ospfv3IfState_Object = MibTableColumn
ospfv3IfState = _Ospfv3IfState_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 12),
    _Ospfv3IfState_Type()
)
ospfv3IfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3IfState.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfState.setDescription("The OSPFv3 interface state. An interface may be in standby state if there are multiple interfaces on the link and another interface is active. The interface may be in Down state if the underlying IPv6 interface is down or if the admin status is 'disabled' either globally or for the interface.")
_Ospfv3IfDesignatedRouter_Type = Ospfv3RouterIdTC
_Ospfv3IfDesignatedRouter_Object = MibTableColumn
ospfv3IfDesignatedRouter = _Ospfv3IfDesignatedRouter_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 13),
    _Ospfv3IfDesignatedRouter_Type()
)
ospfv3IfDesignatedRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3IfDesignatedRouter.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfDesignatedRouter.setDescription("The Router ID of the Designated Router.")
_Ospfv3IfBackupDesignatedRouter_Type = Ospfv3RouterIdTC
_Ospfv3IfBackupDesignatedRouter_Object = MibTableColumn
ospfv3IfBackupDesignatedRouter = _Ospfv3IfBackupDesignatedRouter_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 14),
    _Ospfv3IfBackupDesignatedRouter_Type()
)
ospfv3IfBackupDesignatedRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3IfBackupDesignatedRouter.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfBackupDesignatedRouter.setDescription("The Router ID of the Backup Designated Router.")
_Ospfv3IfEvents_Type = Counter32
_Ospfv3IfEvents_Object = MibTableColumn
ospfv3IfEvents = _Ospfv3IfEvents_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 15),
    _Ospfv3IfEvents_Type()
)
ospfv3IfEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3IfEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfEvents.setDescription("The number of times this OSPFv3 interface has changed its state or an error has occurred. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")
_Ospfv3IfRowStatus_Type = RowStatus
_Ospfv3IfRowStatus_Object = MibTableColumn
ospfv3IfRowStatus = _Ospfv3IfRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 16),
    _Ospfv3IfRowStatus_Type()
)
ospfv3IfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfRowStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _Ospfv3IfDemand_Type(TruthValue):
    """Custom type ospfv3IfDemand based on TruthValue"""
    defaultValue = 2


_Ospfv3IfDemand_Type.__name__ = "TruthValue"
_Ospfv3IfDemand_Object = MibTableColumn
ospfv3IfDemand = _Ospfv3IfDemand_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 17),
    _Ospfv3IfDemand_Type()
)
ospfv3IfDemand.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfDemand.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfDemand.setDescription("Indicates whether Demand OSPFv3 procedures (Hello suppression to FULL neighbors and setting the DoNotAge flag on propagated LSAs) should be performed on this interface.")
_Ospfv3IfMetricValue_Type = Metric
_Ospfv3IfMetricValue_Object = MibTableColumn
ospfv3IfMetricValue = _Ospfv3IfMetricValue_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 18),
    _Ospfv3IfMetricValue_Type()
)
ospfv3IfMetricValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfMetricValue.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfMetricValue.setDescription("The metric assigned to this interface. The default value of the metric is 'Reference Bandwidth / ifSpeed'. The value of the reference bandwidth can be set in the ospfv3ReferenceBandwidth object.")
_Ospfv3IfLinkScopeLsaCount_Type = Gauge32
_Ospfv3IfLinkScopeLsaCount_Object = MibTableColumn
ospfv3IfLinkScopeLsaCount = _Ospfv3IfLinkScopeLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 19),
    _Ospfv3IfLinkScopeLsaCount_Type()
)
ospfv3IfLinkScopeLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3IfLinkScopeLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfLinkScopeLsaCount.setDescription("The total number of Link-scope link state advertisements in this link's link state database.")
_Ospfv3IfLinkLsaCksumSum_Type = Unsigned32
_Ospfv3IfLinkLsaCksumSum_Object = MibTableColumn
ospfv3IfLinkLsaCksumSum = _Ospfv3IfLinkLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 20),
    _Ospfv3IfLinkLsaCksumSum_Type()
)
ospfv3IfLinkLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3IfLinkLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfLinkLsaCksumSum.setDescription("The 32-bit unsigned sum of the Link-scope link state advertisements' LS checksums contained in this link's link state database. The sum can be used to determine if there has been a change in a router's link state database or to compare the link state database of two routers.")


class _Ospfv3IfDemandNbrProbe_Type(TruthValue):
    """Custom type ospfv3IfDemandNbrProbe based on TruthValue"""
    defaultValue = 2


_Ospfv3IfDemandNbrProbe_Type.__name__ = "TruthValue"
_Ospfv3IfDemandNbrProbe_Object = MibTableColumn
ospfv3IfDemandNbrProbe = _Ospfv3IfDemandNbrProbe_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 21),
    _Ospfv3IfDemandNbrProbe_Type()
)
ospfv3IfDemandNbrProbe.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbe.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbe.setDescription("Indicates whether or not neighbor probing is enabled to determine whether or not the neighbor is inactive. Neighbor probing is disabled by default.")


class _Ospfv3IfDemandNbrProbeRetransLimit_Type(Unsigned32):
    """Custom type ospfv3IfDemandNbrProbeRetransLimit based on Unsigned32"""
    defaultValue = 10


_Ospfv3IfDemandNbrProbeRetransLimit_Type.__name__ = "Unsigned32"
_Ospfv3IfDemandNbrProbeRetransLimit_Object = MibTableColumn
ospfv3IfDemandNbrProbeRetransLimit = _Ospfv3IfDemandNbrProbeRetransLimit_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 22),
    _Ospfv3IfDemandNbrProbeRetransLimit_Type()
)
ospfv3IfDemandNbrProbeRetransLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbeRetransLimit.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbeRetransLimit.setDescription("The number of consecutive LSA retransmissions before the neighbor is deemed inactive and the neighbor adjacency is brought down.")


class _Ospfv3IfDemandNbrProbeInterval_Type(Unsigned32):
    """Custom type ospfv3IfDemandNbrProbeInterval based on Unsigned32"""
    defaultValue = 120


_Ospfv3IfDemandNbrProbeInterval_Type.__name__ = "Unsigned32"
_Ospfv3IfDemandNbrProbeInterval_Object = MibTableColumn
ospfv3IfDemandNbrProbeInterval = _Ospfv3IfDemandNbrProbeInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 23),
    _Ospfv3IfDemandNbrProbeInterval_Type()
)
ospfv3IfDemandNbrProbeInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbeInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3IfDemandNbrProbeInterval.setDescription("Defines how often the neighbor will be probed.")


class _Ospfv3IfTEDisabled_Type(TruthValue):
    """Custom type ospfv3IfTEDisabled based on TruthValue"""
    defaultValue = 2


_Ospfv3IfTEDisabled_Type.__name__ = "TruthValue"
_Ospfv3IfTEDisabled_Object = MibTableColumn
ospfv3IfTEDisabled = _Ospfv3IfTEDisabled_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 24),
    _Ospfv3IfTEDisabled_Type()
)
ospfv3IfTEDisabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfTEDisabled.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfTEDisabled.setDescription("Indicates whether or not traffic engineering is disabled on the interface when traffic engineering is enabled in the area where the interface is attached. The object is set to the value true (1) to disable traffic engineering on the interface. Traffic engineering is enabled by default on the interface when traffic engineering is enabled in the area where the interface is attached.")


class _Ospfv3IfLinkLSASuppression_Type(TruthValue):
    """Custom type ospfv3IfLinkLSASuppression based on TruthValue"""
    defaultValue = 2


_Ospfv3IfLinkLSASuppression_Type.__name__ = "TruthValue"
_Ospfv3IfLinkLSASuppression_Object = MibTableColumn
ospfv3IfLinkLSASuppression = _Ospfv3IfLinkLSASuppression_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 7, 1, 25),
    _Ospfv3IfLinkLSASuppression_Type()
)
ospfv3IfLinkLSASuppression.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3IfLinkLSASuppression.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfLinkLSASuppression.setReference("OSPF for IPv6, Appendix C.3, Router Interface Parameters")
if mibBuilder.loadTexts:
    ospfv3IfLinkLSASuppression.setDescription("Specifies whether or not link LSA origination is suppressed for broadcast or NBMA interface types. The object is set to value true (1) to suppress the origination.")
_Ospfv3VirtIfTable_Object = MibTable
ospfv3VirtIfTable = _Ospfv3VirtIfTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8)
)
if mibBuilder.loadTexts:
    ospfv3VirtIfTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfTable.setReference("OSPF for IPv6, Appendix C.4, Virtual Link Parameters")
if mibBuilder.loadTexts:
    ospfv3VirtIfTable.setDescription("Information about this router's virtual interfaces that the OSPFv3 Process is configured to carry on.")
_Ospfv3VirtIfEntry_Object = MibTableRow
ospfv3VirtIfEntry = _Ospfv3VirtIfEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1)
)
ospfv3VirtIfEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3VirtIfAreaId"),
    (0, "OSPFV3-MIB", "ospfv3VirtIfNeighbor"),
)
if mibBuilder.loadTexts:
    ospfv3VirtIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfEntry.setDescription("Information about a single virtual interface. The information in this table is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3VirtIfAreaId_Type = Ospfv3AreaIdTC
_Ospfv3VirtIfAreaId_Object = MibTableColumn
ospfv3VirtIfAreaId = _Ospfv3VirtIfAreaId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 1),
    _Ospfv3VirtIfAreaId_Type()
)
ospfv3VirtIfAreaId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtIfAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfAreaId.setDescription("The transit area that the virtual link traverses. By definition, this is not Area 0.")
_Ospfv3VirtIfNeighbor_Type = Ospfv3RouterIdTC
_Ospfv3VirtIfNeighbor_Object = MibTableColumn
ospfv3VirtIfNeighbor = _Ospfv3VirtIfNeighbor_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 2),
    _Ospfv3VirtIfNeighbor_Type()
)
ospfv3VirtIfNeighbor.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtIfNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfNeighbor.setDescription("The Router ID of the virtual neighbor.")
_Ospfv3VirtIfIndex_Type = InterfaceIndex
_Ospfv3VirtIfIndex_Object = MibTableColumn
ospfv3VirtIfIndex = _Ospfv3VirtIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 3),
    _Ospfv3VirtIfIndex_Type()
)
ospfv3VirtIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfIndex.setDescription("The local interface index assigned by the OSPFv3 Process to this OSPFv3 virtual interface. It is advertised in Hellos sent over the virtual link and in the router's router-LSAs.")
_Ospfv3VirtIfInstId_Type = Ospfv3IfInstIdTC
_Ospfv3VirtIfInstId_Object = MibTableColumn
ospfv3VirtIfInstId = _Ospfv3VirtIfInstId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 4),
    _Ospfv3VirtIfInstId_Type()
)
ospfv3VirtIfInstId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtIfInstId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfInstId.setDescription("The local Interface Instance ID assigned by the OSPFv3 Process to this OSPFv3 virtual interface.")


class _Ospfv3VirtIfTransitDelay_Type(Ospfv3UpToRefreshIntervalTC):
    """Custom type ospfv3VirtIfTransitDelay based on Ospfv3UpToRefreshIntervalTC"""
    defaultValue = 1


_Ospfv3VirtIfTransitDelay_Type.__name__ = "Ospfv3UpToRefreshIntervalTC"
_Ospfv3VirtIfTransitDelay_Object = MibTableColumn
ospfv3VirtIfTransitDelay = _Ospfv3VirtIfTransitDelay_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 5),
    _Ospfv3VirtIfTransitDelay_Type()
)
ospfv3VirtIfTransitDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3VirtIfTransitDelay.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfTransitDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3VirtIfTransitDelay.setDescription("The estimated number of seconds it takes to transmit a Link State Update packet over this interface.")


class _Ospfv3VirtIfRetransInterval_Type(Ospfv3UpToRefreshIntervalTC):
    """Custom type ospfv3VirtIfRetransInterval based on Ospfv3UpToRefreshIntervalTC"""
    defaultValue = 5


_Ospfv3VirtIfRetransInterval_Type.__name__ = "Ospfv3UpToRefreshIntervalTC"
_Ospfv3VirtIfRetransInterval_Object = MibTableColumn
ospfv3VirtIfRetransInterval = _Ospfv3VirtIfRetransInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 6),
    _Ospfv3VirtIfRetransInterval_Type()
)
ospfv3VirtIfRetransInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3VirtIfRetransInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfRetransInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3VirtIfRetransInterval.setDescription("The number of seconds between link state advertisement retransmissions for adjacencies belonging to this interface. This value is also used when retransmitting database description and Link State Request packets. This value should be well over the expected round-trip time.")


class _Ospfv3VirtIfHelloInterval_Type(HelloRange):
    """Custom type ospfv3VirtIfHelloInterval based on HelloRange"""
    defaultValue = 10


_Ospfv3VirtIfHelloInterval_Type.__name__ = "HelloRange"
_Ospfv3VirtIfHelloInterval_Object = MibTableColumn
ospfv3VirtIfHelloInterval = _Ospfv3VirtIfHelloInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 7),
    _Ospfv3VirtIfHelloInterval_Type()
)
ospfv3VirtIfHelloInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3VirtIfHelloInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfHelloInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3VirtIfHelloInterval.setDescription("The length of time, in seconds, between the Hello packets that the router sends on the interface. This value must be the same for the virtual neighbor.")


class _Ospfv3VirtIfRtrDeadInterval_Type(Ospfv3DeadIntervalRangeTC):
    """Custom type ospfv3VirtIfRtrDeadInterval based on Ospfv3DeadIntervalRangeTC"""
    defaultValue = 60


_Ospfv3VirtIfRtrDeadInterval_Type.__name__ = "Ospfv3DeadIntervalRangeTC"
_Ospfv3VirtIfRtrDeadInterval_Object = MibTableColumn
ospfv3VirtIfRtrDeadInterval = _Ospfv3VirtIfRtrDeadInterval_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 8),
    _Ospfv3VirtIfRtrDeadInterval_Type()
)
ospfv3VirtIfRtrDeadInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3VirtIfRtrDeadInterval.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfRtrDeadInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3VirtIfRtrDeadInterval.setDescription("The number of seconds that a router's Hello packets have not been seen before its neighbors declare the router down. This should be some multiple of the Hello interval. This value must be the same for the virtual neighbor.")


class _Ospfv3VirtIfState_Type(Integer32):
    """Custom type ospfv3VirtIfState based on Integer32"""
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


_Ospfv3VirtIfState_Type.__name__ = "Integer32"
_Ospfv3VirtIfState_Object = MibTableColumn
ospfv3VirtIfState = _Ospfv3VirtIfState_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 9),
    _Ospfv3VirtIfState_Type()
)
ospfv3VirtIfState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtIfState.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfState.setDescription("OSPF virtual interface states. The same encoding as the ospfV3IfTable is used.")
_Ospfv3VirtIfEvents_Type = Counter32
_Ospfv3VirtIfEvents_Object = MibTableColumn
ospfv3VirtIfEvents = _Ospfv3VirtIfEvents_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 10),
    _Ospfv3VirtIfEvents_Type()
)
ospfv3VirtIfEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtIfEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfEvents.setDescription("The number of state changes or error events on this virtual link. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")
_Ospfv3VirtIfRowStatus_Type = RowStatus
_Ospfv3VirtIfRowStatus_Object = MibTableColumn
ospfv3VirtIfRowStatus = _Ospfv3VirtIfRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 11),
    _Ospfv3VirtIfRowStatus_Type()
)
ospfv3VirtIfRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3VirtIfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfRowStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")
_Ospfv3VirtIfLinkScopeLsaCount_Type = Gauge32
_Ospfv3VirtIfLinkScopeLsaCount_Object = MibTableColumn
ospfv3VirtIfLinkScopeLsaCount = _Ospfv3VirtIfLinkScopeLsaCount_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 12),
    _Ospfv3VirtIfLinkScopeLsaCount_Type()
)
ospfv3VirtIfLinkScopeLsaCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtIfLinkScopeLsaCount.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfLinkScopeLsaCount.setDescription("The total number of Link-scope link state advertisements in this virtual link's link state database.")
_Ospfv3VirtIfLinkLsaCksumSum_Type = Unsigned32
_Ospfv3VirtIfLinkLsaCksumSum_Object = MibTableColumn
ospfv3VirtIfLinkLsaCksumSum = _Ospfv3VirtIfLinkLsaCksumSum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 8, 1, 13),
    _Ospfv3VirtIfLinkLsaCksumSum_Type()
)
ospfv3VirtIfLinkLsaCksumSum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtIfLinkLsaCksumSum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfLinkLsaCksumSum.setDescription("The 32-bit unsigned sum of the Link-scope link state advertisements' LS checksums contained in this virtual link's link state database. The sum can be used to determine if there has been a change in a router's link state database or to compare the link state database of two routers.")
_Ospfv3NbrTable_Object = MibTable
ospfv3NbrTable = _Ospfv3NbrTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9)
)
if mibBuilder.loadTexts:
    ospfv3NbrTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrTable.setReference("OSPF Version 2, Section 10, The Neighbor Data Structure")
if mibBuilder.loadTexts:
    ospfv3NbrTable.setDescription("A table describing all neighbors in the locality of the OSPFv3 router.")
_Ospfv3NbrEntry_Object = MibTableRow
ospfv3NbrEntry = _Ospfv3NbrEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1)
)
ospfv3NbrEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3NbrIfIndex"),
    (0, "OSPFV3-MIB", "ospfv3NbrIfInstId"),
    (0, "OSPFV3-MIB", "ospfv3NbrRtrId"),
)
if mibBuilder.loadTexts:
    ospfv3NbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrEntry.setReference("OSPF Version 2, Section 10, The Neighbor Data Structure")
if mibBuilder.loadTexts:
    ospfv3NbrEntry.setDescription("The information regarding a single neighbor.")
_Ospfv3NbrIfIndex_Type = InterfaceIndex
_Ospfv3NbrIfIndex_Object = MibTableColumn
ospfv3NbrIfIndex = _Ospfv3NbrIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 1),
    _Ospfv3NbrIfIndex_Type()
)
ospfv3NbrIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3NbrIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrIfIndex.setDescription("The Local Link ID of the link over which the neighbor can be reached.")
_Ospfv3NbrIfInstId_Type = Ospfv3IfInstIdTC
_Ospfv3NbrIfInstId_Object = MibTableColumn
ospfv3NbrIfInstId = _Ospfv3NbrIfInstId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 2),
    _Ospfv3NbrIfInstId_Type()
)
ospfv3NbrIfInstId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3NbrIfInstId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrIfInstId.setDescription("Interface instance over which the neighbor can be reached. This ID has local link significance only.")
_Ospfv3NbrRtrId_Type = Ospfv3RouterIdTC
_Ospfv3NbrRtrId_Object = MibTableColumn
ospfv3NbrRtrId = _Ospfv3NbrRtrId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 3),
    _Ospfv3NbrRtrId_Type()
)
ospfv3NbrRtrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3NbrRtrId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrRtrId.setDescription("A 32-bit unsigned integer uniquely identifying the neighboring router in the Autonomous System.")
_Ospfv3NbrAddressType_Type = InetAddressType
_Ospfv3NbrAddressType_Object = MibTableColumn
ospfv3NbrAddressType = _Ospfv3NbrAddressType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 4),
    _Ospfv3NbrAddressType_Type()
)
ospfv3NbrAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrAddressType.setDescription("The address type of ospfv3NbrAddress. Only IPv6 addresses without zone index are expected.")
_Ospfv3NbrAddress_Type = InetAddress
_Ospfv3NbrAddress_Object = MibTableColumn
ospfv3NbrAddress = _Ospfv3NbrAddress_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 5),
    _Ospfv3NbrAddress_Type()
)
ospfv3NbrAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrAddress.setDescription("The IPv6 address of the neighbor associated with the local link.")
_Ospfv3NbrOptions_Type = Integer32
_Ospfv3NbrOptions_Object = MibTableColumn
ospfv3NbrOptions = _Ospfv3NbrOptions_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 6),
    _Ospfv3NbrOptions_Type()
)
ospfv3NbrOptions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrOptions.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrOptions.setReference("OSPF for IPv6, Appendix A.2, The Options Field")
if mibBuilder.loadTexts:
    ospfv3NbrOptions.setDescription("A bit mask corresponding to the neighbor's options field.")
_Ospfv3NbrPriority_Type = DesignatedRouterPriority
_Ospfv3NbrPriority_Object = MibTableColumn
ospfv3NbrPriority = _Ospfv3NbrPriority_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 7),
    _Ospfv3NbrPriority_Type()
)
ospfv3NbrPriority.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrPriority.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrPriority.setDescription("The priority of this neighbor in the designated- router election algorithm. The value 0 signifies that the neighbor is not eligible to become the Designated Router on this particular network.")


class _Ospfv3NbrState_Type(Integer32):
    """Custom type ospfv3NbrState based on Integer32"""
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


_Ospfv3NbrState_Type.__name__ = "Integer32"
_Ospfv3NbrState_Object = MibTableColumn
ospfv3NbrState = _Ospfv3NbrState_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 8),
    _Ospfv3NbrState_Type()
)
ospfv3NbrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrState.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrState.setReference("OSPF Version 2, Section 10.1, Neighbor states")
if mibBuilder.loadTexts:
    ospfv3NbrState.setDescription("The state of the relationship with this neighbor.")
_Ospfv3NbrEvents_Type = Counter32
_Ospfv3NbrEvents_Object = MibTableColumn
ospfv3NbrEvents = _Ospfv3NbrEvents_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 9),
    _Ospfv3NbrEvents_Type()
)
ospfv3NbrEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrEvents.setDescription("The number of times this neighbor relationship has changed state or an error has occurred. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")
_Ospfv3NbrLsRetransQLen_Type = Gauge32
_Ospfv3NbrLsRetransQLen_Object = MibTableColumn
ospfv3NbrLsRetransQLen = _Ospfv3NbrLsRetransQLen_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 10),
    _Ospfv3NbrLsRetransQLen_Type()
)
ospfv3NbrLsRetransQLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrLsRetransQLen.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrLsRetransQLen.setDescription("The current length of the retransmission queue.")
_Ospfv3NbrHelloSuppressed_Type = TruthValue
_Ospfv3NbrHelloSuppressed_Object = MibTableColumn
ospfv3NbrHelloSuppressed = _Ospfv3NbrHelloSuppressed_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 11),
    _Ospfv3NbrHelloSuppressed_Type()
)
ospfv3NbrHelloSuppressed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrHelloSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrHelloSuppressed.setDescription("Indicates whether Hellos are being suppressed to the neighbor.")
_Ospfv3NbrIfId_Type = InterfaceIndex
_Ospfv3NbrIfId_Object = MibTableColumn
ospfv3NbrIfId = _Ospfv3NbrIfId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 12),
    _Ospfv3NbrIfId_Type()
)
ospfv3NbrIfId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrIfId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrIfId.setDescription("The Interface ID that the neighbor advertises in its Hello packets on this link, that is, the neighbor's local interface index.")


class _Ospfv3NbrRestartHelperStatus_Type(Integer32):
    """Custom type ospfv3NbrRestartHelperStatus based on Integer32"""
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


_Ospfv3NbrRestartHelperStatus_Type.__name__ = "Integer32"
_Ospfv3NbrRestartHelperStatus_Object = MibTableColumn
ospfv3NbrRestartHelperStatus = _Ospfv3NbrRestartHelperStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 13),
    _Ospfv3NbrRestartHelperStatus_Type()
)
ospfv3NbrRestartHelperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperStatus.setDescription("Indicates whether the router is acting as a graceful restart helper for the neighbor.")
_Ospfv3NbrRestartHelperAge_Type = Ospfv3UpToRefreshIntervalTC
_Ospfv3NbrRestartHelperAge_Object = MibTableColumn
ospfv3NbrRestartHelperAge = _Ospfv3NbrRestartHelperAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 14),
    _Ospfv3NbrRestartHelperAge_Type()
)
ospfv3NbrRestartHelperAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperAge.setDescription("Remaining time in current OSPF graceful restart interval, if the router is acting as a restart helper for the neighbor.")


class _Ospfv3NbrRestartHelperExitReason_Type(Integer32):
    """Custom type ospfv3NbrRestartHelperExitReason based on Integer32"""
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


_Ospfv3NbrRestartHelperExitReason_Type.__name__ = "Integer32"
_Ospfv3NbrRestartHelperExitReason_Object = MibTableColumn
ospfv3NbrRestartHelperExitReason = _Ospfv3NbrRestartHelperExitReason_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 9, 1, 15),
    _Ospfv3NbrRestartHelperExitReason_Type()
)
ospfv3NbrRestartHelperExitReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperExitReason.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperExitReason.setDescription("Describes the outcome of the last attempt at acting as a graceful restart helper for the neighbor. none: no restart has yet been attempted. inProgress: a restart attempt is currently underway. completed: the last restart completed successfully. timedOut: the last restart timed out. topologyChanged: the last restart was aborted due to a topology change.")
_Ospfv3CfgNbrTable_Object = MibTable
ospfv3CfgNbrTable = _Ospfv3CfgNbrTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10)
)
if mibBuilder.loadTexts:
    ospfv3CfgNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrTable.setReference("OSPF Version 2, Section 10, The Neighbor Data Structure")
if mibBuilder.loadTexts:
    ospfv3CfgNbrTable.setDescription("A table describing all configured neighbors. The Configured Neighbors table just gives OSPFv3 information for sending OSPFv3 packets to potential neighbors and is typically used on NBMA and Point-to-Multipoint networks. Once a Hello is received from a neighbor in the Configured Neighbor table, an entry for that neighbor is created in the Neighbor table and adjacency state is maintained there. Neighbors on multi-access or Point-to-Point networks can use multicast addressing, so only Neighbor table entries are created for them.")
_Ospfv3CfgNbrEntry_Object = MibTableRow
ospfv3CfgNbrEntry = _Ospfv3CfgNbrEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1)
)
ospfv3CfgNbrEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3CfgNbrIfIndex"),
    (0, "OSPFV3-MIB", "ospfv3CfgNbrIfInstId"),
    (0, "OSPFV3-MIB", "ospfv3CfgNbrAddressType"),
    (0, "OSPFV3-MIB", "ospfv3CfgNbrAddress"),
)
if mibBuilder.loadTexts:
    ospfv3CfgNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrEntry.setReference("OSPF Version 2, Section 10, The Neighbor Data Structure")
if mibBuilder.loadTexts:
    ospfv3CfgNbrEntry.setDescription("The information regarding a single configured neighbor. The information in this table is persistent, and when written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3CfgNbrIfIndex_Type = InterfaceIndex
_Ospfv3CfgNbrIfIndex_Object = MibTableColumn
ospfv3CfgNbrIfIndex = _Ospfv3CfgNbrIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1, 1),
    _Ospfv3CfgNbrIfIndex_Type()
)
ospfv3CfgNbrIfIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3CfgNbrIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrIfIndex.setDescription("The Local Link ID of the link over which the neighbor can be reached.")
_Ospfv3CfgNbrIfInstId_Type = Ospfv3IfInstIdTC
_Ospfv3CfgNbrIfInstId_Object = MibTableColumn
ospfv3CfgNbrIfInstId = _Ospfv3CfgNbrIfInstId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1, 2),
    _Ospfv3CfgNbrIfInstId_Type()
)
ospfv3CfgNbrIfInstId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3CfgNbrIfInstId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrIfInstId.setDescription("Interface instance over which the neighbor can be reached. This ID has local link significance only.")
_Ospfv3CfgNbrAddressType_Type = InetAddressType
_Ospfv3CfgNbrAddressType_Object = MibTableColumn
ospfv3CfgNbrAddressType = _Ospfv3CfgNbrAddressType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1, 3),
    _Ospfv3CfgNbrAddressType_Type()
)
ospfv3CfgNbrAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3CfgNbrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrAddressType.setDescription("The address type of ospfv3NbrAddress. Only IPv6 addresses without zone index are expected.")
_Ospfv3CfgNbrAddress_Type = InetAddress
_Ospfv3CfgNbrAddress_Object = MibTableColumn
ospfv3CfgNbrAddress = _Ospfv3CfgNbrAddress_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1, 4),
    _Ospfv3CfgNbrAddress_Type()
)
ospfv3CfgNbrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3CfgNbrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrAddress.setDescription("The IPv6 address of the neighbor associated with the local link.")


class _Ospfv3CfgNbrPriority_Type(DesignatedRouterPriority):
    """Custom type ospfv3CfgNbrPriority based on DesignatedRouterPriority"""
    defaultValue = 1


_Ospfv3CfgNbrPriority_Type.__name__ = "DesignatedRouterPriority"
_Ospfv3CfgNbrPriority_Object = MibTableColumn
ospfv3CfgNbrPriority = _Ospfv3CfgNbrPriority_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1, 5),
    _Ospfv3CfgNbrPriority_Type()
)
ospfv3CfgNbrPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3CfgNbrPriority.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrPriority.setDescription("The priority of this neighbor in the designated- router election algorithm. The value 0 signifies that the neighbor is not eligible to become the Designated Router on this particular network.")
_Ospfv3CfgNbrRowStatus_Type = RowStatus
_Ospfv3CfgNbrRowStatus_Object = MibTableColumn
ospfv3CfgNbrRowStatus = _Ospfv3CfgNbrRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 10, 1, 6),
    _Ospfv3CfgNbrRowStatus_Type()
)
ospfv3CfgNbrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3CfgNbrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrRowStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")
_Ospfv3VirtNbrTable_Object = MibTable
ospfv3VirtNbrTable = _Ospfv3VirtNbrTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11)
)
if mibBuilder.loadTexts:
    ospfv3VirtNbrTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrTable.setReference("OSPF Version 2, Section 15, Virtual Links")
if mibBuilder.loadTexts:
    ospfv3VirtNbrTable.setDescription("A table describing all virtual neighbors.")
_Ospfv3VirtNbrEntry_Object = MibTableRow
ospfv3VirtNbrEntry = _Ospfv3VirtNbrEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1)
)
ospfv3VirtNbrEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3VirtNbrArea"),
    (0, "OSPFV3-MIB", "ospfv3VirtNbrRtrId"),
)
if mibBuilder.loadTexts:
    ospfv3VirtNbrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrEntry.setDescription("Virtual neighbor information.")
_Ospfv3VirtNbrArea_Type = Ospfv3AreaIdTC
_Ospfv3VirtNbrArea_Object = MibTableColumn
ospfv3VirtNbrArea = _Ospfv3VirtNbrArea_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 1),
    _Ospfv3VirtNbrArea_Type()
)
ospfv3VirtNbrArea.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtNbrArea.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrArea.setDescription("The transit area Identifier.")
_Ospfv3VirtNbrRtrId_Type = Ospfv3RouterIdTC
_Ospfv3VirtNbrRtrId_Object = MibTableColumn
ospfv3VirtNbrRtrId = _Ospfv3VirtNbrRtrId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 2),
    _Ospfv3VirtNbrRtrId_Type()
)
ospfv3VirtNbrRtrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRtrId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRtrId.setDescription("A 32-bit integer uniquely identifying the neighboring router in the Autonomous System.")
_Ospfv3VirtNbrIfIndex_Type = InterfaceIndex
_Ospfv3VirtNbrIfIndex_Object = MibTableColumn
ospfv3VirtNbrIfIndex = _Ospfv3VirtNbrIfIndex_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 3),
    _Ospfv3VirtNbrIfIndex_Type()
)
ospfv3VirtNbrIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrIfIndex.setDescription("The local Interface ID for the virtual link over which the neighbor can be reached.")
_Ospfv3VirtNbrIfInstId_Type = Ospfv3IfInstIdTC
_Ospfv3VirtNbrIfInstId_Object = MibTableColumn
ospfv3VirtNbrIfInstId = _Ospfv3VirtNbrIfInstId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 4),
    _Ospfv3VirtNbrIfInstId_Type()
)
ospfv3VirtNbrIfInstId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrIfInstId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrIfInstId.setDescription("The interface instance for the virtual link over which the neighbor can be reached.")
_Ospfv3VirtNbrAddressType_Type = InetAddressType
_Ospfv3VirtNbrAddressType_Object = MibTableColumn
ospfv3VirtNbrAddressType = _Ospfv3VirtNbrAddressType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 5),
    _Ospfv3VirtNbrAddressType_Type()
)
ospfv3VirtNbrAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrAddressType.setDescription("The address type of ospfv3VirtNbrAddress. Only IPv6 addresses without zone index are expected.")
_Ospfv3VirtNbrAddress_Type = InetAddress
_Ospfv3VirtNbrAddress_Object = MibTableColumn
ospfv3VirtNbrAddress = _Ospfv3VirtNbrAddress_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 6),
    _Ospfv3VirtNbrAddress_Type()
)
ospfv3VirtNbrAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrAddress.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrAddress.setDescription("The IPv6 address advertised by this virtual neighbor. It must be a global scope address.")
_Ospfv3VirtNbrOptions_Type = Integer32
_Ospfv3VirtNbrOptions_Object = MibTableColumn
ospfv3VirtNbrOptions = _Ospfv3VirtNbrOptions_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 7),
    _Ospfv3VirtNbrOptions_Type()
)
ospfv3VirtNbrOptions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrOptions.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrOptions.setReference("OSPF for IPv6, Appendix A.2, The Options Field")
if mibBuilder.loadTexts:
    ospfv3VirtNbrOptions.setDescription("A bit mask corresponding to the neighbor's options field.")


class _Ospfv3VirtNbrState_Type(Integer32):
    """Custom type ospfv3VirtNbrState based on Integer32"""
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


_Ospfv3VirtNbrState_Type.__name__ = "Integer32"
_Ospfv3VirtNbrState_Object = MibTableColumn
ospfv3VirtNbrState = _Ospfv3VirtNbrState_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 8),
    _Ospfv3VirtNbrState_Type()
)
ospfv3VirtNbrState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrState.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrState.setDescription("The state of the virtual neighbor relationship.")
_Ospfv3VirtNbrEvents_Type = Counter32
_Ospfv3VirtNbrEvents_Object = MibTableColumn
ospfv3VirtNbrEvents = _Ospfv3VirtNbrEvents_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 9),
    _Ospfv3VirtNbrEvents_Type()
)
ospfv3VirtNbrEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrEvents.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrEvents.setDescription("The number of times this virtual link has changed its state or an error has occurred. Discontinuities in the value of this counter can occur at re-initialization of the management system and at other times as indicated by the value of ospfv3DiscontinuityTime.")
_Ospfv3VirtNbrLsRetransQLen_Type = Gauge32
_Ospfv3VirtNbrLsRetransQLen_Object = MibTableColumn
ospfv3VirtNbrLsRetransQLen = _Ospfv3VirtNbrLsRetransQLen_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 10),
    _Ospfv3VirtNbrLsRetransQLen_Type()
)
ospfv3VirtNbrLsRetransQLen.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrLsRetransQLen.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrLsRetransQLen.setDescription("The current length of the retransmission queue.")
_Ospfv3VirtNbrHelloSuppressed_Type = TruthValue
_Ospfv3VirtNbrHelloSuppressed_Object = MibTableColumn
ospfv3VirtNbrHelloSuppressed = _Ospfv3VirtNbrHelloSuppressed_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 11),
    _Ospfv3VirtNbrHelloSuppressed_Type()
)
ospfv3VirtNbrHelloSuppressed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrHelloSuppressed.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrHelloSuppressed.setDescription("Indicates whether Hellos are being suppressed to the neighbor.")
_Ospfv3VirtNbrIfId_Type = InterfaceIndex
_Ospfv3VirtNbrIfId_Object = MibTableColumn
ospfv3VirtNbrIfId = _Ospfv3VirtNbrIfId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 12),
    _Ospfv3VirtNbrIfId_Type()
)
ospfv3VirtNbrIfId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrIfId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrIfId.setDescription("The Interface ID that the neighbor advertises in its Hello packets on this virtual link, that is, the neighbor's local Interface ID.")


class _Ospfv3VirtNbrRestartHelperStatus_Type(Integer32):
    """Custom type ospfv3VirtNbrRestartHelperStatus based on Integer32"""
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


_Ospfv3VirtNbrRestartHelperStatus_Type.__name__ = "Integer32"
_Ospfv3VirtNbrRestartHelperStatus_Object = MibTableColumn
ospfv3VirtNbrRestartHelperStatus = _Ospfv3VirtNbrRestartHelperStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 13),
    _Ospfv3VirtNbrRestartHelperStatus_Type()
)
ospfv3VirtNbrRestartHelperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperStatus.setDescription("Indicates whether the router is acting as a graceful restart helper for the neighbor.")
_Ospfv3VirtNbrRestartHelperAge_Type = Ospfv3UpToRefreshIntervalTC
_Ospfv3VirtNbrRestartHelperAge_Object = MibTableColumn
ospfv3VirtNbrRestartHelperAge = _Ospfv3VirtNbrRestartHelperAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 14),
    _Ospfv3VirtNbrRestartHelperAge_Type()
)
ospfv3VirtNbrRestartHelperAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperAge.setDescription("Remaining time in the current OSPF graceful restart interval, if the router is acting as a restart helper for the neighbor.")


class _Ospfv3VirtNbrRestartHelperExitReason_Type(Integer32):
    """Custom type ospfv3VirtNbrRestartHelperExitReason based on Integer32"""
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


_Ospfv3VirtNbrRestartHelperExitReason_Type.__name__ = "Integer32"
_Ospfv3VirtNbrRestartHelperExitReason_Object = MibTableColumn
ospfv3VirtNbrRestartHelperExitReason = _Ospfv3VirtNbrRestartHelperExitReason_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 11, 1, 15),
    _Ospfv3VirtNbrRestartHelperExitReason_Type()
)
ospfv3VirtNbrRestartHelperExitReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperExitReason.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperExitReason.setDescription("Describes the outcome of the last attempt at acting as a graceful restart helper for the neighbor. none: no restart has yet been attempted. inProgress: a restart attempt is currently underway. completed: the last restart completed successfully. timedOut: the last restart timed out. topologyChanged: the last restart was aborted due to a topology change.")
_Ospfv3AreaAggregateTable_Object = MibTable
ospfv3AreaAggregateTable = _Ospfv3AreaAggregateTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12)
)
if mibBuilder.loadTexts:
    ospfv3AreaAggregateTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateTable.setDescription("The Area Aggregate Table acts as an adjunct to the Area Table. It describes those address aggregates that are configured to be propagated from an area. Its purpose is to reduce the amount of information that is known beyond an area's borders. A range of IPv6 prefixes specified by a prefix / prefix length pair. Note that if ranges are configured such that one range subsumes another range, the most specific match is the preferred one.")
_Ospfv3AreaAggregateEntry_Object = MibTableRow
ospfv3AreaAggregateEntry = _Ospfv3AreaAggregateEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1)
)
ospfv3AreaAggregateEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3AreaAggregateAreaID"),
    (0, "OSPFV3-MIB", "ospfv3AreaAggregateAreaLsdbType"),
    (0, "OSPFV3-MIB", "ospfv3AreaAggregatePrefixType"),
    (0, "OSPFV3-MIB", "ospfv3AreaAggregatePrefix"),
    (0, "OSPFV3-MIB", "ospfv3AreaAggregatePrefixLength"),
)
if mibBuilder.loadTexts:
    ospfv3AreaAggregateEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateEntry.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateEntry.setDescription("A single area aggregate entry. Information in this table is persistent, and when this object is written, the entity SHOULD save the change to non-volatile storage.")
_Ospfv3AreaAggregateAreaID_Type = Ospfv3AreaIdTC
_Ospfv3AreaAggregateAreaID_Object = MibTableColumn
ospfv3AreaAggregateAreaID = _Ospfv3AreaAggregateAreaID_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 1),
    _Ospfv3AreaAggregateAreaID_Type()
)
ospfv3AreaAggregateAreaID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateAreaID.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateAreaID.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateAreaID.setDescription("The area the Address Aggregate is to be found within.")


class _Ospfv3AreaAggregateAreaLsdbType_Type(Integer32):
    """Custom type ospfv3AreaAggregateAreaLsdbType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(8195,
              8199)
        )
    )
    namedValues = NamedValues(
        *(("interAreaPrefixLsa", 8195),
          ("nssaExternalLsa", 8199))
    )


_Ospfv3AreaAggregateAreaLsdbType_Type.__name__ = "Integer32"
_Ospfv3AreaAggregateAreaLsdbType_Object = MibTableColumn
ospfv3AreaAggregateAreaLsdbType = _Ospfv3AreaAggregateAreaLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 2),
    _Ospfv3AreaAggregateAreaLsdbType_Type()
)
ospfv3AreaAggregateAreaLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateAreaLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateAreaLsdbType.setReference("OSPF Version 2, Appendix A.4.1, The LSA header")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateAreaLsdbType.setDescription("The type of the Address Aggregate. This field specifies the Area LSDB type that this Address Aggregate applies to.")
_Ospfv3AreaAggregatePrefixType_Type = InetAddressType
_Ospfv3AreaAggregatePrefixType_Object = MibTableColumn
ospfv3AreaAggregatePrefixType = _Ospfv3AreaAggregatePrefixType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 3),
    _Ospfv3AreaAggregatePrefixType_Type()
)
ospfv3AreaAggregatePrefixType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefixType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefixType.setDescription("The prefix type of ospfv3AreaAggregatePrefix. Only IPv6 addresses are expected.")


class _Ospfv3AreaAggregatePrefix_Type(InetAddress):
    """Custom type ospfv3AreaAggregatePrefix based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 16),
    )


_Ospfv3AreaAggregatePrefix_Type.__name__ = "InetAddress"
_Ospfv3AreaAggregatePrefix_Object = MibTableColumn
ospfv3AreaAggregatePrefix = _Ospfv3AreaAggregatePrefix_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 4),
    _Ospfv3AreaAggregatePrefix_Type()
)
ospfv3AreaAggregatePrefix.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefix.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefix.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefix.setDescription("The IPv6 prefix.")


class _Ospfv3AreaAggregatePrefixLength_Type(InetAddressPrefixLength):
    """Custom type ospfv3AreaAggregatePrefixLength based on InetAddressPrefixLength"""
    subtypeSpec = InetAddressPrefixLength.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(3, 128),
    )


_Ospfv3AreaAggregatePrefixLength_Type.__name__ = "InetAddressPrefixLength"
_Ospfv3AreaAggregatePrefixLength_Object = MibTableColumn
ospfv3AreaAggregatePrefixLength = _Ospfv3AreaAggregatePrefixLength_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 5),
    _Ospfv3AreaAggregatePrefixLength_Type()
)
ospfv3AreaAggregatePrefixLength.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefixLength.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefixLength.setUnits("bits")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefixLength.setReference("OSPF Version 2, Appendix C.2, Area parameters")
if mibBuilder.loadTexts:
    ospfv3AreaAggregatePrefixLength.setDescription("The length of the prefix (in bits). A prefix can not be shorter than 3 bits.")
_Ospfv3AreaAggregateRowStatus_Type = RowStatus
_Ospfv3AreaAggregateRowStatus_Object = MibTableColumn
ospfv3AreaAggregateRowStatus = _Ospfv3AreaAggregateRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 6),
    _Ospfv3AreaAggregateRowStatus_Type()
)
ospfv3AreaAggregateRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateRowStatus.setDescription("This object permits management of the table by facilitating actions such as row creation, construction, and destruction. The value of this object has no effect on whether other objects in this conceptual row can be modified.")


class _Ospfv3AreaAggregateEffect_Type(Integer32):
    """Custom type ospfv3AreaAggregateEffect based on Integer32"""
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


_Ospfv3AreaAggregateEffect_Type.__name__ = "Integer32"
_Ospfv3AreaAggregateEffect_Object = MibTableColumn
ospfv3AreaAggregateEffect = _Ospfv3AreaAggregateEffect_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 7),
    _Ospfv3AreaAggregateEffect_Type()
)
ospfv3AreaAggregateEffect.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateEffect.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateEffect.setDescription("Prefixes subsumed by ranges will either trigger the advertisement of the indicated aggregate (advertiseMatching) or result in the prefix not being advertised at all outside the area.")


class _Ospfv3AreaAggregateRouteTag_Type(Unsigned32):
    """Custom type ospfv3AreaAggregateRouteTag based on Unsigned32"""
    defaultValue = 0


_Ospfv3AreaAggregateRouteTag_Type.__name__ = "Unsigned32"
_Ospfv3AreaAggregateRouteTag_Object = MibTableColumn
ospfv3AreaAggregateRouteTag = _Ospfv3AreaAggregateRouteTag_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 12, 1, 8),
    _Ospfv3AreaAggregateRouteTag_Type()
)
ospfv3AreaAggregateRouteTag.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateRouteTag.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateRouteTag.setDescription("This tag is advertised only in the summarized As-External LSA when summarizing from NSSA-LSAs to AS-External-LSAs.")
_Ospfv3VirtLinkLsdbTable_Object = MibTable
ospfv3VirtLinkLsdbTable = _Ospfv3VirtLinkLsdbTable_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13)
)
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbTable.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbTable.setDescription("The OSPFv3 Process's Link-scope LSDB for virtual interfaces. The LSDB contains the Link-scope link state advertisements from virtual interfaces.")
_Ospfv3VirtLinkLsdbEntry_Object = MibTableRow
ospfv3VirtLinkLsdbEntry = _Ospfv3VirtLinkLsdbEntry_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1)
)
ospfv3VirtLinkLsdbEntry.setIndexNames(
    (0, "OSPFV3-MIB", "ospfv3VirtLinkLsdbIfAreaId"),
    (0, "OSPFV3-MIB", "ospfv3VirtLinkLsdbIfNeighbor"),
    (0, "OSPFV3-MIB", "ospfv3VirtLinkLsdbType"),
    (0, "OSPFV3-MIB", "ospfv3VirtLinkLsdbRouterId"),
    (0, "OSPFV3-MIB", "ospfv3VirtLinkLsdbLsid"),
)
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbEntry.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbEntry.setDescription("A single Link-scope link state advertisement for a virtual interface.")
_Ospfv3VirtLinkLsdbIfAreaId_Type = Ospfv3AreaIdTC
_Ospfv3VirtLinkLsdbIfAreaId_Object = MibTableColumn
ospfv3VirtLinkLsdbIfAreaId = _Ospfv3VirtLinkLsdbIfAreaId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 1),
    _Ospfv3VirtLinkLsdbIfAreaId_Type()
)
ospfv3VirtLinkLsdbIfAreaId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbIfAreaId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbIfAreaId.setDescription("The transit area that the virtual link traverses. By definition, this is not Area 0.")
_Ospfv3VirtLinkLsdbIfNeighbor_Type = Ospfv3RouterIdTC
_Ospfv3VirtLinkLsdbIfNeighbor_Object = MibTableColumn
ospfv3VirtLinkLsdbIfNeighbor = _Ospfv3VirtLinkLsdbIfNeighbor_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 2),
    _Ospfv3VirtLinkLsdbIfNeighbor_Type()
)
ospfv3VirtLinkLsdbIfNeighbor.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbIfNeighbor.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbIfNeighbor.setDescription("The Router ID of the virtual neighbor.")


class _Ospfv3VirtLinkLsdbType_Type(Unsigned32):
    """Custom type ospfv3VirtLinkLsdbType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_Ospfv3VirtLinkLsdbType_Type.__name__ = "Unsigned32"
_Ospfv3VirtLinkLsdbType_Object = MibTableColumn
ospfv3VirtLinkLsdbType = _Ospfv3VirtLinkLsdbType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 3),
    _Ospfv3VirtLinkLsdbType_Type()
)
ospfv3VirtLinkLsdbType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbType.setDescription("The type of the link state advertisement. Each link state type has a separate advertisement format. Link-scope LSAs unrecognized by the router are also stored in this database.")
_Ospfv3VirtLinkLsdbRouterId_Type = Ospfv3RouterIdTC
_Ospfv3VirtLinkLsdbRouterId_Object = MibTableColumn
ospfv3VirtLinkLsdbRouterId = _Ospfv3VirtLinkLsdbRouterId_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 4),
    _Ospfv3VirtLinkLsdbRouterId_Type()
)
ospfv3VirtLinkLsdbRouterId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbRouterId.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbRouterId.setReference("OSPF Version 2, Appendix C.1, Global parameters")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbRouterId.setDescription("The 32-bit number that uniquely identifies the originating router in the Autonomous System.")
_Ospfv3VirtLinkLsdbLsid_Type = Ospfv3LsIdTC
_Ospfv3VirtLinkLsdbLsid_Object = MibTableColumn
ospfv3VirtLinkLsdbLsid = _Ospfv3VirtLinkLsdbLsid_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 5),
    _Ospfv3VirtLinkLsdbLsid_Type()
)
ospfv3VirtLinkLsdbLsid.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbLsid.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbLsid.setDescription("The Link State ID is an LS type-specific field containing a unique identifier; it identifies the piece of the routing domain that is being described by the advertisement. In contrast to OSPFv2, the LSID has no addressing semantics.")
_Ospfv3VirtLinkLsdbSequence_Type = Ospfv3LsaSequenceTC
_Ospfv3VirtLinkLsdbSequence_Object = MibTableColumn
ospfv3VirtLinkLsdbSequence = _Ospfv3VirtLinkLsdbSequence_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 6),
    _Ospfv3VirtLinkLsdbSequence_Type()
)
ospfv3VirtLinkLsdbSequence.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbSequence.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbSequence.setReference("OSPF Version 2, Section 12.1.6, LS sequence number")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbSequence.setDescription("The sequence number field is a signed 32-bit integer. It is used to detect old and duplicate link state advertisements. The space of sequence numbers is linearly ordered. The larger the sequence number, the more recent the advertisement.")
_Ospfv3VirtLinkLsdbAge_Type = Ospfv3LsaAgeTC
_Ospfv3VirtLinkLsdbAge_Object = MibTableColumn
ospfv3VirtLinkLsdbAge = _Ospfv3VirtLinkLsdbAge_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 7),
    _Ospfv3VirtLinkLsdbAge_Type()
)
ospfv3VirtLinkLsdbAge.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbAge.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbAge.setUnits("seconds")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbAge.setReference("OSPF Version 2, Section 12.1.1, LS age; Extending OSPF to Support Demand Circuits, Section 2.2, The LS age field.")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbAge.setDescription("This field is the age of the link state advertisement in seconds. The high-order bit of the LS age field is considered the DoNotAge bit for support of on-demand circuits.")
_Ospfv3VirtLinkLsdbChecksum_Type = Integer32
_Ospfv3VirtLinkLsdbChecksum_Object = MibTableColumn
ospfv3VirtLinkLsdbChecksum = _Ospfv3VirtLinkLsdbChecksum_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 8),
    _Ospfv3VirtLinkLsdbChecksum_Type()
)
ospfv3VirtLinkLsdbChecksum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbChecksum.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbChecksum.setReference("OSPF Version 2, Section 12.1.7, LS checksum")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbChecksum.setDescription("This field is the checksum of the complete contents of the advertisement, excepting the age field. The age field is excepted so that an advertisement's age can be incremented without updating the checksum. The checksum used is the same that is used for ISO connectionless datagrams; it is commonly referred to as the Fletcher checksum.")


class _Ospfv3VirtLinkLsdbAdvertisement_Type(OctetString):
    """Custom type ospfv3VirtLinkLsdbAdvertisement based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 65535),
    )


_Ospfv3VirtLinkLsdbAdvertisement_Type.__name__ = "OctetString"
_Ospfv3VirtLinkLsdbAdvertisement_Object = MibTableColumn
ospfv3VirtLinkLsdbAdvertisement = _Ospfv3VirtLinkLsdbAdvertisement_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 9),
    _Ospfv3VirtLinkLsdbAdvertisement_Type()
)
ospfv3VirtLinkLsdbAdvertisement.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbAdvertisement.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbAdvertisement.setDescription("The entire link state advertisement, including its header.")
_Ospfv3VirtLinkLsdbTypeKnown_Type = TruthValue
_Ospfv3VirtLinkLsdbTypeKnown_Object = MibTableColumn
ospfv3VirtLinkLsdbTypeKnown = _Ospfv3VirtLinkLsdbTypeKnown_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 13, 1, 10),
    _Ospfv3VirtLinkLsdbTypeKnown_Type()
)
ospfv3VirtLinkLsdbTypeKnown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbTypeKnown.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbTypeKnown.setDescription("The value true (1) indicates that the LSA type is recognized by this router.")
_Ospfv3NotificationEntry_ObjectIdentity = ObjectIdentity
ospfv3NotificationEntry = _Ospfv3NotificationEntry_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 1, 14)
)


class _Ospfv3ConfigErrorType_Type(Integer32):
    """Custom type ospfv3ConfigErrorType based on Integer32"""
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
              10)
        )
    )
    namedValues = NamedValues(
        *(("badVersion", 1),
          ("areaMismatch", 2),
          ("unknownNbmaNbr", 3),
          ("unknownVirtualNbr", 4),
          ("helloIntervalMismatch", 5),
          ("deadIntervalMismatch", 6),
          ("optionMismatch", 7),
          ("mtuMismatch", 8),
          ("duplicateRouterId", 9),
          ("noError", 10))
    )


_Ospfv3ConfigErrorType_Type.__name__ = "Integer32"
_Ospfv3ConfigErrorType_Object = MibScalar
ospfv3ConfigErrorType = _Ospfv3ConfigErrorType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 14, 1),
    _Ospfv3ConfigErrorType_Type()
)
ospfv3ConfigErrorType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ospfv3ConfigErrorType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3ConfigErrorType.setDescription("Potential types of configuration conflicts. Used by the ospfv3ConfigError and ospfv3ConfigVirtError notifications.")


class _Ospfv3PacketType_Type(Integer32):
    """Custom type ospfv3PacketType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("hello", 1),
          ("dbDescript", 2),
          ("lsReq", 3),
          ("lsUpdate", 4),
          ("lsAck", 5),
          ("nullPacket", 6))
    )


_Ospfv3PacketType_Type.__name__ = "Integer32"
_Ospfv3PacketType_Object = MibScalar
ospfv3PacketType = _Ospfv3PacketType_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 14, 2),
    _Ospfv3PacketType_Type()
)
ospfv3PacketType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ospfv3PacketType.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3PacketType.setDescription("OSPFv3 packet types.")
_Ospfv3PacketSrc_Type = InetAddressIPv6
_Ospfv3PacketSrc_Object = MibScalar
ospfv3PacketSrc = _Ospfv3PacketSrc_Object(
    (1, 3, 6, 1, 2, 1, 191, 1, 14, 3),
    _Ospfv3PacketSrc_Type()
)
ospfv3PacketSrc.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ospfv3PacketSrc.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3PacketSrc.setDescription("The IPv6 address of an inbound packet that cannot be identified by a neighbor instance. Only IPv6 addresses without zone index are expected.")
_Ospfv3Conformance_ObjectIdentity = ObjectIdentity
ospfv3Conformance = _Ospfv3Conformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 2)
)
_Ospfv3Groups_ObjectIdentity = ObjectIdentity
ospfv3Groups = _Ospfv3Groups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 2, 1)
)
_Ospfv3Compliances_ObjectIdentity = ObjectIdentity
ospfv3Compliances = _Ospfv3Compliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 191, 2, 2)
)

# Managed Objects groups

ospfv3BasicGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 1)
)
ospfv3BasicGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3AdminStatus"),
        ("OSPFV3-MIB", "ospfv3VersionNumber"),
        ("OSPFV3-MIB", "ospfv3AreaBdrRtrStatus"),
        ("OSPFV3-MIB", "ospfv3ASBdrRtrStatus"),
        ("OSPFV3-MIB", "ospfv3AsScopeLsaCount"),
        ("OSPFV3-MIB", "ospfv3AsScopeLsaCksumSum"),
        ("OSPFV3-MIB", "ospfv3OriginateNewLsas"),
        ("OSPFV3-MIB", "ospfv3RxNewLsas"),
        ("OSPFV3-MIB", "ospfv3ExtLsaCount"),
        ("OSPFV3-MIB", "ospfv3ExtAreaLsdbLimit"),
        ("OSPFV3-MIB", "ospfv3ExitOverflowInterval"),
        ("OSPFV3-MIB", "ospfv3DemandExtensions"),
        ("OSPFV3-MIB", "ospfv3ReferenceBandwidth"),
        ("OSPFV3-MIB", "ospfv3RestartSupport"),
        ("OSPFV3-MIB", "ospfv3RestartInterval"),
        ("OSPFV3-MIB", "ospfv3RestartStrictLsaChecking"),
        ("OSPFV3-MIB", "ospfv3RestartStatus"),
        ("OSPFV3-MIB", "ospfv3RestartAge"),
        ("OSPFV3-MIB", "ospfv3RestartExitReason"),
        ("OSPFV3-MIB", "ospfv3NotificationEnable"),
        ("OSPFV3-MIB", "ospfv3StubRouterSupport"),
        ("OSPFV3-MIB", "ospfv3StubRouterAdvertisement"),
        ("OSPFV3-MIB", "ospfv3DiscontinuityTime"),
        ("OSPFV3-MIB", "ospfv3RestartTime"))
)
if mibBuilder.loadTexts:
    ospfv3BasicGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3BasicGroup.setDescription("These objects are used for managing/monitoring OSPFv3 global parameters.")

ospfv3AreaGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 2)
)
ospfv3AreaGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3AreaImportAsExtern"),
        ("OSPFV3-MIB", "ospfv3AreaSpfRuns"),
        ("OSPFV3-MIB", "ospfv3AreaBdrRtrCount"),
        ("OSPFV3-MIB", "ospfv3AreaAsBdrRtrCount"),
        ("OSPFV3-MIB", "ospfv3AreaScopeLsaCount"),
        ("OSPFV3-MIB", "ospfv3AreaScopeLsaCksumSum"),
        ("OSPFV3-MIB", "ospfv3AreaSummary"),
        ("OSPFV3-MIB", "ospfv3AreaRowStatus"),
        ("OSPFV3-MIB", "ospfv3AreaStubMetric"),
        ("OSPFV3-MIB", "ospfv3AreaNssaTranslatorRole"),
        ("OSPFV3-MIB", "ospfv3AreaNssaTranslatorState"),
        ("OSPFV3-MIB", "ospfv3AreaNssaTranslatorStabInterval"),
        ("OSPFV3-MIB", "ospfv3AreaNssaTranslatorEvents"),
        ("OSPFV3-MIB", "ospfv3AreaStubMetricType"),
        ("OSPFV3-MIB", "ospfv3AreaTEEnabled"))
)
if mibBuilder.loadTexts:
    ospfv3AreaGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaGroup.setDescription("These objects are used for OSPFv3 systems supporting areas.")

ospfv3AsLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 3)
)
ospfv3AsLsdbGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3AsLsdbSequence"),
        ("OSPFV3-MIB", "ospfv3AsLsdbAge"),
        ("OSPFV3-MIB", "ospfv3AsLsdbChecksum"),
        ("OSPFV3-MIB", "ospfv3AsLsdbAdvertisement"),
        ("OSPFV3-MIB", "ospfv3AsLsdbTypeKnown"))
)
if mibBuilder.loadTexts:
    ospfv3AsLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AsLsdbGroup.setDescription("These objects are used for OSPFv3 systems that display their AS-scope link state database.")

ospfv3AreaLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 4)
)
ospfv3AreaLsdbGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3AreaLsdbSequence"),
        ("OSPFV3-MIB", "ospfv3AreaLsdbAge"),
        ("OSPFV3-MIB", "ospfv3AreaLsdbChecksum"),
        ("OSPFV3-MIB", "ospfv3AreaLsdbAdvertisement"),
        ("OSPFV3-MIB", "ospfv3AreaLsdbTypeKnown"))
)
if mibBuilder.loadTexts:
    ospfv3AreaLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaLsdbGroup.setDescription("These objects are used for OSPFv3 systems that display their Area-scope link state database.")

ospfv3LinkLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 5)
)
ospfv3LinkLsdbGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3LinkLsdbSequence"),
        ("OSPFV3-MIB", "ospfv3LinkLsdbAge"),
        ("OSPFV3-MIB", "ospfv3LinkLsdbChecksum"),
        ("OSPFV3-MIB", "ospfv3LinkLsdbAdvertisement"),
        ("OSPFV3-MIB", "ospfv3LinkLsdbTypeKnown"))
)
if mibBuilder.loadTexts:
    ospfv3LinkLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3LinkLsdbGroup.setDescription("These objects are used for OSPFv3 systems that display their Link-scope link state database for non-virtual interfaces.")

ospfv3HostGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 6)
)
ospfv3HostGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3HostMetric"),
        ("OSPFV3-MIB", "ospfv3HostRowStatus"),
        ("OSPFV3-MIB", "ospfv3HostAreaID"))
)
if mibBuilder.loadTexts:
    ospfv3HostGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3HostGroup.setDescription("These objects are used for OSPFv3 systems that support attached hosts.")

ospfv3IfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 7)
)
ospfv3IfGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3IfAreaId"),
        ("OSPFV3-MIB", "ospfv3IfType"),
        ("OSPFV3-MIB", "ospfv3IfAdminStatus"),
        ("OSPFV3-MIB", "ospfv3IfRtrPriority"),
        ("OSPFV3-MIB", "ospfv3IfTransitDelay"),
        ("OSPFV3-MIB", "ospfv3IfRetransInterval"),
        ("OSPFV3-MIB", "ospfv3IfHelloInterval"),
        ("OSPFV3-MIB", "ospfv3IfRtrDeadInterval"),
        ("OSPFV3-MIB", "ospfv3IfPollInterval"),
        ("OSPFV3-MIB", "ospfv3IfState"),
        ("OSPFV3-MIB", "ospfv3IfDesignatedRouter"),
        ("OSPFV3-MIB", "ospfv3IfBackupDesignatedRouter"),
        ("OSPFV3-MIB", "ospfv3IfEvents"),
        ("OSPFV3-MIB", "ospfv3IfRowStatus"),
        ("OSPFV3-MIB", "ospfv3IfDemand"),
        ("OSPFV3-MIB", "ospfv3IfMetricValue"),
        ("OSPFV3-MIB", "ospfv3IfLinkScopeLsaCount"),
        ("OSPFV3-MIB", "ospfv3IfLinkLsaCksumSum"),
        ("OSPFV3-MIB", "ospfv3IfDemandNbrProbe"),
        ("OSPFV3-MIB", "ospfv3IfDemandNbrProbeRetransLimit"),
        ("OSPFV3-MIB", "ospfv3IfDemandNbrProbeInterval"),
        ("OSPFV3-MIB", "ospfv3IfTEDisabled"),
        ("OSPFV3-MIB", "ospfv3IfLinkLSASuppression"))
)
if mibBuilder.loadTexts:
    ospfv3IfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3IfGroup.setDescription("These interface objects are used for managing/monitoring OSPFv3 interfaces.")

ospfv3VirtIfGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 8)
)
ospfv3VirtIfGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3VirtIfIndex"),
        ("OSPFV3-MIB", "ospfv3VirtIfInstId"),
        ("OSPFV3-MIB", "ospfv3VirtIfTransitDelay"),
        ("OSPFV3-MIB", "ospfv3VirtIfRetransInterval"),
        ("OSPFV3-MIB", "ospfv3VirtIfHelloInterval"),
        ("OSPFV3-MIB", "ospfv3VirtIfRtrDeadInterval"),
        ("OSPFV3-MIB", "ospfv3VirtIfState"),
        ("OSPFV3-MIB", "ospfv3VirtIfEvents"),
        ("OSPFV3-MIB", "ospfv3VirtIfRowStatus"),
        ("OSPFV3-MIB", "ospfv3VirtIfLinkScopeLsaCount"),
        ("OSPFV3-MIB", "ospfv3VirtIfLinkLsaCksumSum"))
)
if mibBuilder.loadTexts:
    ospfv3VirtIfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtIfGroup.setDescription("These virtual interface objects are used for managing/monitoring OSPFv3 virtual interfaces.")

ospfv3NbrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 9)
)
ospfv3NbrGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3NbrAddressType"),
        ("OSPFV3-MIB", "ospfv3NbrAddress"),
        ("OSPFV3-MIB", "ospfv3NbrOptions"),
        ("OSPFV3-MIB", "ospfv3NbrPriority"),
        ("OSPFV3-MIB", "ospfv3NbrState"),
        ("OSPFV3-MIB", "ospfv3NbrEvents"),
        ("OSPFV3-MIB", "ospfv3NbrLsRetransQLen"),
        ("OSPFV3-MIB", "ospfv3NbrHelloSuppressed"),
        ("OSPFV3-MIB", "ospfv3NbrIfId"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperStatus"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperAge"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfv3NbrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NbrGroup.setDescription("These neighbor objects are used for managing/monitoring OSPFv3 neighbors.")

ospfv3CfgNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 10)
)
ospfv3CfgNbrGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3CfgNbrPriority"),
        ("OSPFV3-MIB", "ospfv3CfgNbrRowStatus"))
)
if mibBuilder.loadTexts:
    ospfv3CfgNbrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3CfgNbrGroup.setDescription("These configured neighbor objects are used for managing/monitoring OSPFv3-configured neighbors.")

ospfv3VirtNbrGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 11)
)
ospfv3VirtNbrGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3VirtNbrIfIndex"),
        ("OSPFV3-MIB", "ospfv3VirtNbrIfInstId"),
        ("OSPFV3-MIB", "ospfv3VirtNbrAddressType"),
        ("OSPFV3-MIB", "ospfv3VirtNbrAddress"),
        ("OSPFV3-MIB", "ospfv3VirtNbrOptions"),
        ("OSPFV3-MIB", "ospfv3VirtNbrState"),
        ("OSPFV3-MIB", "ospfv3VirtNbrEvents"),
        ("OSPFV3-MIB", "ospfv3VirtNbrLsRetransQLen"),
        ("OSPFV3-MIB", "ospfv3VirtNbrHelloSuppressed"),
        ("OSPFV3-MIB", "ospfv3VirtNbrIfId"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperStatus"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperAge"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfv3VirtNbrGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtNbrGroup.setDescription("These virtual neighbor objects are used for managing/monitoring OSPFv3 virtual neighbors.")

ospfv3AreaAggregateGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 12)
)
ospfv3AreaAggregateGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3AreaAggregateRowStatus"),
        ("OSPFV3-MIB", "ospfv3AreaAggregateEffect"),
        ("OSPFV3-MIB", "ospfv3AreaAggregateRouteTag"))
)
if mibBuilder.loadTexts:
    ospfv3AreaAggregateGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3AreaAggregateGroup.setDescription("These area aggregate objects are required for aggregating OSPFv3 prefixes for summarization across areas.")

ospfv3VirtLinkLsdbGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 13)
)
ospfv3VirtLinkLsdbGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3VirtLinkLsdbSequence"),
        ("OSPFV3-MIB", "ospfv3VirtLinkLsdbAge"),
        ("OSPFV3-MIB", "ospfv3VirtLinkLsdbChecksum"),
        ("OSPFV3-MIB", "ospfv3VirtLinkLsdbAdvertisement"),
        ("OSPFV3-MIB", "ospfv3VirtLinkLsdbTypeKnown"))
)
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3VirtLinkLsdbGroup.setDescription("These objects are used for OSPFv3 systems that display their Link-scope link state database for virtual interfaces.")

ospfv3NotificationObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 14)
)
ospfv3NotificationObjectGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3ConfigErrorType"),
        ("OSPFV3-MIB", "ospfv3PacketType"),
        ("OSPFV3-MIB", "ospfv3PacketSrc"))
)
if mibBuilder.loadTexts:
    ospfv3NotificationObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ospfv3NotificationObjectGroup.setDescription("These objects are used to record notification parameters.")


# Notification objects

ospfv3VirtIfStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 1)
)
ospfv3VirtIfStateChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3VirtIfState"))
)
if mibBuilder.loadTexts:
    ospfv3VirtIfStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3VirtIfStateChange.setDescription("An ospfv3VirtIfStateChange notification signifies that there has been a change in the state of an OSPFv3 virtual interface. This notification should be generated when the interface state regresses (e.g., goes from Point-to-Point to Down) or progresses to a terminal state (i.e., Point-to-Point).")

ospfv3NbrStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 2)
)
ospfv3NbrStateChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3NbrState"))
)
if mibBuilder.loadTexts:
    ospfv3NbrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3NbrStateChange.setDescription("An ospfv3NbrStateChange notification signifies that there has been a change in the state of a non-virtual OSPFv3 neighbor. This notification should be generated when the neighbor state regresses (e.g., goes from Attempt or Full to 1-Way or Down) or progresses to a terminal state (e.g., 2-Way or Full). When a neighbor transitions from or to Full on non-broadcast multi-access and broadcast networks, the notification should be generated by the Designated Router. A Designated Router transitioning to Down will be noted by ospfIfStateChange.")

ospfv3VirtNbrStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 3)
)
ospfv3VirtNbrStateChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3VirtNbrState"))
)
if mibBuilder.loadTexts:
    ospfv3VirtNbrStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3VirtNbrStateChange.setDescription("An ospfv3VirtNbrStateChange notification signifies that there has been a change in the state of an OSPFv3 virtual neighbor. This notification should be generated when the neighbor state regresses (e.g., goes from Attempt or Full to 1-Way or Down) or progresses to a terminal state (e.g., Full).")

ospfv3IfConfigError = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 4)
)
ospfv3IfConfigError.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3IfState"),
        ("OSPFV3-MIB", "ospfv3PacketSrc"),
        ("OSPFV3-MIB", "ospfv3ConfigErrorType"),
        ("OSPFV3-MIB", "ospfv3PacketType"))
)
if mibBuilder.loadTexts:
    ospfv3IfConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3IfConfigError.setDescription("An ospfv3IfConfigError notification signifies that a packet has been received on a non-virtual interface from a router whose configuration parameters conflict with this router's configuration parameters. Note that the event optionMismatch should cause a notification only if it prevents an adjacency from forming.")

ospfv3VirtIfConfigError = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 5)
)
ospfv3VirtIfConfigError.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3VirtIfState"),
        ("OSPFV3-MIB", "ospfv3ConfigErrorType"),
        ("OSPFV3-MIB", "ospfv3PacketType"))
)
if mibBuilder.loadTexts:
    ospfv3VirtIfConfigError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3VirtIfConfigError.setDescription("An ospfv3VirtIfConfigError notification signifies that a packet has been received on a virtual interface from a router whose configuration parameters conflict with this router's configuration parameters. Note that the event optionMismatch should cause a notification only if it prevents an adjacency from forming.")

ospfv3IfRxBadPacket = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 6)
)
ospfv3IfRxBadPacket.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3IfState"),
        ("OSPFV3-MIB", "ospfv3PacketSrc"),
        ("OSPFV3-MIB", "ospfv3PacketType"))
)
if mibBuilder.loadTexts:
    ospfv3IfRxBadPacket.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3IfRxBadPacket.setDescription("An ospfv3IfRxBadPacket notification signifies that an OSPFv3 packet that cannot be parsed has been received on a non-virtual interface.")

ospfv3VirtIfRxBadPacket = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 7)
)
ospfv3VirtIfRxBadPacket.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3VirtIfState"),
        ("OSPFV3-MIB", "ospfv3PacketType"))
)
if mibBuilder.loadTexts:
    ospfv3VirtIfRxBadPacket.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3VirtIfRxBadPacket.setDescription("An ospfv3VirtIfRxBadPacket notification signifies that an OSPFv3 packet that cannot be parsed has been received on a virtual interface.")

ospfv3LsdbOverflow = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 8)
)
ospfv3LsdbOverflow.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3ExtAreaLsdbLimit"))
)
if mibBuilder.loadTexts:
    ospfv3LsdbOverflow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3LsdbOverflow.setDescription("An ospfv3LsdbOverflow notification signifies that the number of LSAs in the router's link state database has exceeded ospfv3ExtAreaLsdbLimit.")

ospfv3LsdbApproachingOverflow = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 9)
)
ospfv3LsdbApproachingOverflow.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3ExtAreaLsdbLimit"))
)
if mibBuilder.loadTexts:
    ospfv3LsdbApproachingOverflow.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3LsdbApproachingOverflow.setDescription("An ospfv3LsdbApproachingOverflow notification signifies that the number of LSAs in the router's link state database has exceeded ninety percent of ospfv3ExtAreaLsdbLimit.")

ospfv3IfStateChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 10)
)
ospfv3IfStateChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3IfState"))
)
if mibBuilder.loadTexts:
    ospfv3IfStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3IfStateChange.setDescription("An ospfv3IfStateChange notification signifies that there has been a change in the state of a non-virtual OSPFv3 interface. This notification should be generated when the interface state regresses (e.g., goes from DR to Down) or progresses to a terminal state (i.e., Point-to-Point, DR Other, DR, or Backup).")

ospfv3NssaTranslatorStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 11)
)
ospfv3NssaTranslatorStatusChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3AreaNssaTranslatorState"))
)
if mibBuilder.loadTexts:
    ospfv3NssaTranslatorStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3NssaTranslatorStatusChange.setDescription("An ospfv3NssaTranslatorStatusChange notification indicates that there has been a change in the router's ability to translate OSPFv3 NSSA LSAs into OSPFv3 External LSAs. This notification should be generated when the Translator Status transitions from or to any defined status on a per-area basis.")

ospfv3RestartStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 12)
)
ospfv3RestartStatusChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3RestartStatus"),
        ("OSPFV3-MIB", "ospfv3RestartInterval"),
        ("OSPFV3-MIB", "ospfv3RestartExitReason"))
)
if mibBuilder.loadTexts:
    ospfv3RestartStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3RestartStatusChange.setDescription("An ospfv3RestartStatusChange notification signifies that there has been a change in the graceful restart state for the router. This notification should be generated when the router restart status changes.")

ospfv3NbrRestartHelperStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 13)
)
ospfv3NbrRestartHelperStatusChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperStatus"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperAge"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3NbrRestartHelperStatusChange.setDescription("An ospfv3NbrRestartHelperStatusChange notification signifies that there has been a change in the graceful restart helper state for the neighbor. This notification should be generated when the neighbor restart helper status transitions for a neighbor.")

ospfv3VirtNbrRestartHelperStatusChange = NotificationType(
    (1, 3, 6, 1, 2, 1, 191, 0, 14)
)
ospfv3VirtNbrRestartHelperStatusChange.setObjects(
      *(("OSPFV3-MIB", "ospfv3RouterId"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperStatus"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperAge"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperExitReason"))
)
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3VirtNbrRestartHelperStatusChange.setDescription("An ospfv3VirtNbrRestartHelperStatusChange notification signifies that there has been a change in the graceful restart helper state for the virtual neighbor. This notification should be generated when the virtual neighbor restart helper status transitions for a virtual neighbor.")


# Notifications groups

ospfv3NotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 191, 2, 1, 15)
)
ospfv3NotificationGroup.setObjects(
      *(("OSPFV3-MIB", "ospfv3VirtIfStateChange"),
        ("OSPFV3-MIB", "ospfv3NbrStateChange"),
        ("OSPFV3-MIB", "ospfv3VirtNbrStateChange"),
        ("OSPFV3-MIB", "ospfv3IfConfigError"),
        ("OSPFV3-MIB", "ospfv3VirtIfConfigError"),
        ("OSPFV3-MIB", "ospfv3IfRxBadPacket"),
        ("OSPFV3-MIB", "ospfv3VirtIfRxBadPacket"),
        ("OSPFV3-MIB", "ospfv3LsdbOverflow"),
        ("OSPFV3-MIB", "ospfv3LsdbApproachingOverflow"),
        ("OSPFV3-MIB", "ospfv3IfStateChange"),
        ("OSPFV3-MIB", "ospfv3NssaTranslatorStatusChange"),
        ("OSPFV3-MIB", "ospfv3RestartStatusChange"),
        ("OSPFV3-MIB", "ospfv3NbrRestartHelperStatusChange"),
        ("OSPFV3-MIB", "ospfv3VirtNbrRestartHelperStatusChange"))
)
if mibBuilder.loadTexts:
    ospfv3NotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3NotificationGroup.setDescription("This group is used for OSPFv3 notifications.")


# Agent capabilities


# Module compliance

ospfv3FullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 191, 2, 2, 1)
)
ospfv3FullCompliance.setObjects(
      *(("OSPFV3-MIB", "ospfv3BasicGroup"),
        ("OSPFV3-MIB", "ospfv3AreaGroup"),
        ("OSPFV3-MIB", "ospfv3IfGroup"),
        ("OSPFV3-MIB", "ospfv3VirtIfGroup"),
        ("OSPFV3-MIB", "ospfv3NbrGroup"),
        ("OSPFV3-MIB", "ospfv3CfgNbrGroup"),
        ("OSPFV3-MIB", "ospfv3VirtNbrGroup"),
        ("OSPFV3-MIB", "ospfv3AreaAggregateGroup"),
        ("OSPFV3-MIB", "ospfv3AsLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3AreaLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3LinkLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3VirtLinkLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3HostGroup"),
        ("OSPFV3-MIB", "ospfv3NotificationObjectGroup"),
        ("OSPFV3-MIB", "ospfv3NotificationGroup"))
)
if mibBuilder.loadTexts:
    ospfv3FullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3FullCompliance.setDescription("The compliance statement")

ospfv3ReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 191, 2, 2, 2)
)
ospfv3ReadOnlyCompliance.setObjects(
      *(("OSPFV3-MIB", "ospfv3BasicGroup"),
        ("OSPFV3-MIB", "ospfv3AreaGroup"),
        ("OSPFV3-MIB", "ospfv3IfGroup"),
        ("OSPFV3-MIB", "ospfv3VirtIfGroup"),
        ("OSPFV3-MIB", "ospfv3NbrGroup"),
        ("OSPFV3-MIB", "ospfv3CfgNbrGroup"),
        ("OSPFV3-MIB", "ospfv3VirtNbrGroup"),
        ("OSPFV3-MIB", "ospfv3AreaAggregateGroup"),
        ("OSPFV3-MIB", "ospfv3AsLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3AreaLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3LinkLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3VirtLinkLsdbGroup"),
        ("OSPFV3-MIB", "ospfv3HostGroup"),
        ("OSPFV3-MIB", "ospfv3NotificationObjectGroup"),
        ("OSPFV3-MIB", "ospfv3NotificationGroup"))
)
if mibBuilder.loadTexts:
    ospfv3ReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ospfv3ReadOnlyCompliance.setDescription("When this MIB module is implemented without support for read-create (i.e., in read-only mode), the implementation can claim read-only compliance. Such a device can then be monitored, but cannot be configured with this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "OSPFV3-MIB",
    **{"Ospfv3UpToRefreshIntervalTC": Ospfv3UpToRefreshIntervalTC,
       "Ospfv3DeadIntervalRangeTC": Ospfv3DeadIntervalRangeTC,
       "Ospfv3RouterIdTC": Ospfv3RouterIdTC,
       "Ospfv3LsIdTC": Ospfv3LsIdTC,
       "Ospfv3AreaIdTC": Ospfv3AreaIdTC,
       "Ospfv3IfInstIdTC": Ospfv3IfInstIdTC,
       "Ospfv3LsaSequenceTC": Ospfv3LsaSequenceTC,
       "Ospfv3LsaAgeTC": Ospfv3LsaAgeTC,
       "ospfv3MIB": ospfv3MIB,
       "ospfv3Notifications": ospfv3Notifications,
       "ospfv3VirtIfStateChange": ospfv3VirtIfStateChange,
       "ospfv3NbrStateChange": ospfv3NbrStateChange,
       "ospfv3VirtNbrStateChange": ospfv3VirtNbrStateChange,
       "ospfv3IfConfigError": ospfv3IfConfigError,
       "ospfv3VirtIfConfigError": ospfv3VirtIfConfigError,
       "ospfv3IfRxBadPacket": ospfv3IfRxBadPacket,
       "ospfv3VirtIfRxBadPacket": ospfv3VirtIfRxBadPacket,
       "ospfv3LsdbOverflow": ospfv3LsdbOverflow,
       "ospfv3LsdbApproachingOverflow": ospfv3LsdbApproachingOverflow,
       "ospfv3IfStateChange": ospfv3IfStateChange,
       "ospfv3NssaTranslatorStatusChange": ospfv3NssaTranslatorStatusChange,
       "ospfv3RestartStatusChange": ospfv3RestartStatusChange,
       "ospfv3NbrRestartHelperStatusChange": ospfv3NbrRestartHelperStatusChange,
       "ospfv3VirtNbrRestartHelperStatusChange": ospfv3VirtNbrRestartHelperStatusChange,
       "ospfv3Objects": ospfv3Objects,
       "ospfv3GeneralGroup": ospfv3GeneralGroup,
       "ospfv3RouterId": ospfv3RouterId,
       "ospfv3AdminStatus": ospfv3AdminStatus,
       "ospfv3VersionNumber": ospfv3VersionNumber,
       "ospfv3AreaBdrRtrStatus": ospfv3AreaBdrRtrStatus,
       "ospfv3ASBdrRtrStatus": ospfv3ASBdrRtrStatus,
       "ospfv3AsScopeLsaCount": ospfv3AsScopeLsaCount,
       "ospfv3AsScopeLsaCksumSum": ospfv3AsScopeLsaCksumSum,
       "ospfv3OriginateNewLsas": ospfv3OriginateNewLsas,
       "ospfv3RxNewLsas": ospfv3RxNewLsas,
       "ospfv3ExtLsaCount": ospfv3ExtLsaCount,
       "ospfv3ExtAreaLsdbLimit": ospfv3ExtAreaLsdbLimit,
       "ospfv3ExitOverflowInterval": ospfv3ExitOverflowInterval,
       "ospfv3DemandExtensions": ospfv3DemandExtensions,
       "ospfv3ReferenceBandwidth": ospfv3ReferenceBandwidth,
       "ospfv3RestartSupport": ospfv3RestartSupport,
       "ospfv3RestartInterval": ospfv3RestartInterval,
       "ospfv3RestartStrictLsaChecking": ospfv3RestartStrictLsaChecking,
       "ospfv3RestartStatus": ospfv3RestartStatus,
       "ospfv3RestartAge": ospfv3RestartAge,
       "ospfv3RestartExitReason": ospfv3RestartExitReason,
       "ospfv3NotificationEnable": ospfv3NotificationEnable,
       "ospfv3StubRouterSupport": ospfv3StubRouterSupport,
       "ospfv3StubRouterAdvertisement": ospfv3StubRouterAdvertisement,
       "ospfv3DiscontinuityTime": ospfv3DiscontinuityTime,
       "ospfv3RestartTime": ospfv3RestartTime,
       "ospfv3AreaTable": ospfv3AreaTable,
       "ospfv3AreaEntry": ospfv3AreaEntry,
       "ospfv3AreaId": ospfv3AreaId,
       "ospfv3AreaImportAsExtern": ospfv3AreaImportAsExtern,
       "ospfv3AreaSpfRuns": ospfv3AreaSpfRuns,
       "ospfv3AreaBdrRtrCount": ospfv3AreaBdrRtrCount,
       "ospfv3AreaAsBdrRtrCount": ospfv3AreaAsBdrRtrCount,
       "ospfv3AreaScopeLsaCount": ospfv3AreaScopeLsaCount,
       "ospfv3AreaScopeLsaCksumSum": ospfv3AreaScopeLsaCksumSum,
       "ospfv3AreaSummary": ospfv3AreaSummary,
       "ospfv3AreaRowStatus": ospfv3AreaRowStatus,
       "ospfv3AreaStubMetric": ospfv3AreaStubMetric,
       "ospfv3AreaNssaTranslatorRole": ospfv3AreaNssaTranslatorRole,
       "ospfv3AreaNssaTranslatorState": ospfv3AreaNssaTranslatorState,
       "ospfv3AreaNssaTranslatorStabInterval": ospfv3AreaNssaTranslatorStabInterval,
       "ospfv3AreaNssaTranslatorEvents": ospfv3AreaNssaTranslatorEvents,
       "ospfv3AreaStubMetricType": ospfv3AreaStubMetricType,
       "ospfv3AreaTEEnabled": ospfv3AreaTEEnabled,
       "ospfv3AsLsdbTable": ospfv3AsLsdbTable,
       "ospfv3AsLsdbEntry": ospfv3AsLsdbEntry,
       "ospfv3AsLsdbType": ospfv3AsLsdbType,
       "ospfv3AsLsdbRouterId": ospfv3AsLsdbRouterId,
       "ospfv3AsLsdbLsid": ospfv3AsLsdbLsid,
       "ospfv3AsLsdbSequence": ospfv3AsLsdbSequence,
       "ospfv3AsLsdbAge": ospfv3AsLsdbAge,
       "ospfv3AsLsdbChecksum": ospfv3AsLsdbChecksum,
       "ospfv3AsLsdbAdvertisement": ospfv3AsLsdbAdvertisement,
       "ospfv3AsLsdbTypeKnown": ospfv3AsLsdbTypeKnown,
       "ospfv3AreaLsdbTable": ospfv3AreaLsdbTable,
       "ospfv3AreaLsdbEntry": ospfv3AreaLsdbEntry,
       "ospfv3AreaLsdbAreaId": ospfv3AreaLsdbAreaId,
       "ospfv3AreaLsdbType": ospfv3AreaLsdbType,
       "ospfv3AreaLsdbRouterId": ospfv3AreaLsdbRouterId,
       "ospfv3AreaLsdbLsid": ospfv3AreaLsdbLsid,
       "ospfv3AreaLsdbSequence": ospfv3AreaLsdbSequence,
       "ospfv3AreaLsdbAge": ospfv3AreaLsdbAge,
       "ospfv3AreaLsdbChecksum": ospfv3AreaLsdbChecksum,
       "ospfv3AreaLsdbAdvertisement": ospfv3AreaLsdbAdvertisement,
       "ospfv3AreaLsdbTypeKnown": ospfv3AreaLsdbTypeKnown,
       "ospfv3LinkLsdbTable": ospfv3LinkLsdbTable,
       "ospfv3LinkLsdbEntry": ospfv3LinkLsdbEntry,
       "ospfv3LinkLsdbIfIndex": ospfv3LinkLsdbIfIndex,
       "ospfv3LinkLsdbIfInstId": ospfv3LinkLsdbIfInstId,
       "ospfv3LinkLsdbType": ospfv3LinkLsdbType,
       "ospfv3LinkLsdbRouterId": ospfv3LinkLsdbRouterId,
       "ospfv3LinkLsdbLsid": ospfv3LinkLsdbLsid,
       "ospfv3LinkLsdbSequence": ospfv3LinkLsdbSequence,
       "ospfv3LinkLsdbAge": ospfv3LinkLsdbAge,
       "ospfv3LinkLsdbChecksum": ospfv3LinkLsdbChecksum,
       "ospfv3LinkLsdbAdvertisement": ospfv3LinkLsdbAdvertisement,
       "ospfv3LinkLsdbTypeKnown": ospfv3LinkLsdbTypeKnown,
       "ospfv3HostTable": ospfv3HostTable,
       "ospfv3HostEntry": ospfv3HostEntry,
       "ospfv3HostAddressType": ospfv3HostAddressType,
       "ospfv3HostAddress": ospfv3HostAddress,
       "ospfv3HostMetric": ospfv3HostMetric,
       "ospfv3HostRowStatus": ospfv3HostRowStatus,
       "ospfv3HostAreaID": ospfv3HostAreaID,
       "ospfv3IfTable": ospfv3IfTable,
       "ospfv3IfEntry": ospfv3IfEntry,
       "ospfv3IfIndex": ospfv3IfIndex,
       "ospfv3IfInstId": ospfv3IfInstId,
       "ospfv3IfAreaId": ospfv3IfAreaId,
       "ospfv3IfType": ospfv3IfType,
       "ospfv3IfAdminStatus": ospfv3IfAdminStatus,
       "ospfv3IfRtrPriority": ospfv3IfRtrPriority,
       "ospfv3IfTransitDelay": ospfv3IfTransitDelay,
       "ospfv3IfRetransInterval": ospfv3IfRetransInterval,
       "ospfv3IfHelloInterval": ospfv3IfHelloInterval,
       "ospfv3IfRtrDeadInterval": ospfv3IfRtrDeadInterval,
       "ospfv3IfPollInterval": ospfv3IfPollInterval,
       "ospfv3IfState": ospfv3IfState,
       "ospfv3IfDesignatedRouter": ospfv3IfDesignatedRouter,
       "ospfv3IfBackupDesignatedRouter": ospfv3IfBackupDesignatedRouter,
       "ospfv3IfEvents": ospfv3IfEvents,
       "ospfv3IfRowStatus": ospfv3IfRowStatus,
       "ospfv3IfDemand": ospfv3IfDemand,
       "ospfv3IfMetricValue": ospfv3IfMetricValue,
       "ospfv3IfLinkScopeLsaCount": ospfv3IfLinkScopeLsaCount,
       "ospfv3IfLinkLsaCksumSum": ospfv3IfLinkLsaCksumSum,
       "ospfv3IfDemandNbrProbe": ospfv3IfDemandNbrProbe,
       "ospfv3IfDemandNbrProbeRetransLimit": ospfv3IfDemandNbrProbeRetransLimit,
       "ospfv3IfDemandNbrProbeInterval": ospfv3IfDemandNbrProbeInterval,
       "ospfv3IfTEDisabled": ospfv3IfTEDisabled,
       "ospfv3IfLinkLSASuppression": ospfv3IfLinkLSASuppression,
       "ospfv3VirtIfTable": ospfv3VirtIfTable,
       "ospfv3VirtIfEntry": ospfv3VirtIfEntry,
       "ospfv3VirtIfAreaId": ospfv3VirtIfAreaId,
       "ospfv3VirtIfNeighbor": ospfv3VirtIfNeighbor,
       "ospfv3VirtIfIndex": ospfv3VirtIfIndex,
       "ospfv3VirtIfInstId": ospfv3VirtIfInstId,
       "ospfv3VirtIfTransitDelay": ospfv3VirtIfTransitDelay,
       "ospfv3VirtIfRetransInterval": ospfv3VirtIfRetransInterval,
       "ospfv3VirtIfHelloInterval": ospfv3VirtIfHelloInterval,
       "ospfv3VirtIfRtrDeadInterval": ospfv3VirtIfRtrDeadInterval,
       "ospfv3VirtIfState": ospfv3VirtIfState,
       "ospfv3VirtIfEvents": ospfv3VirtIfEvents,
       "ospfv3VirtIfRowStatus": ospfv3VirtIfRowStatus,
       "ospfv3VirtIfLinkScopeLsaCount": ospfv3VirtIfLinkScopeLsaCount,
       "ospfv3VirtIfLinkLsaCksumSum": ospfv3VirtIfLinkLsaCksumSum,
       "ospfv3NbrTable": ospfv3NbrTable,
       "ospfv3NbrEntry": ospfv3NbrEntry,
       "ospfv3NbrIfIndex": ospfv3NbrIfIndex,
       "ospfv3NbrIfInstId": ospfv3NbrIfInstId,
       "ospfv3NbrRtrId": ospfv3NbrRtrId,
       "ospfv3NbrAddressType": ospfv3NbrAddressType,
       "ospfv3NbrAddress": ospfv3NbrAddress,
       "ospfv3NbrOptions": ospfv3NbrOptions,
       "ospfv3NbrPriority": ospfv3NbrPriority,
       "ospfv3NbrState": ospfv3NbrState,
       "ospfv3NbrEvents": ospfv3NbrEvents,
       "ospfv3NbrLsRetransQLen": ospfv3NbrLsRetransQLen,
       "ospfv3NbrHelloSuppressed": ospfv3NbrHelloSuppressed,
       "ospfv3NbrIfId": ospfv3NbrIfId,
       "ospfv3NbrRestartHelperStatus": ospfv3NbrRestartHelperStatus,
       "ospfv3NbrRestartHelperAge": ospfv3NbrRestartHelperAge,
       "ospfv3NbrRestartHelperExitReason": ospfv3NbrRestartHelperExitReason,
       "ospfv3CfgNbrTable": ospfv3CfgNbrTable,
       "ospfv3CfgNbrEntry": ospfv3CfgNbrEntry,
       "ospfv3CfgNbrIfIndex": ospfv3CfgNbrIfIndex,
       "ospfv3CfgNbrIfInstId": ospfv3CfgNbrIfInstId,
       "ospfv3CfgNbrAddressType": ospfv3CfgNbrAddressType,
       "ospfv3CfgNbrAddress": ospfv3CfgNbrAddress,
       "ospfv3CfgNbrPriority": ospfv3CfgNbrPriority,
       "ospfv3CfgNbrRowStatus": ospfv3CfgNbrRowStatus,
       "ospfv3VirtNbrTable": ospfv3VirtNbrTable,
       "ospfv3VirtNbrEntry": ospfv3VirtNbrEntry,
       "ospfv3VirtNbrArea": ospfv3VirtNbrArea,
       "ospfv3VirtNbrRtrId": ospfv3VirtNbrRtrId,
       "ospfv3VirtNbrIfIndex": ospfv3VirtNbrIfIndex,
       "ospfv3VirtNbrIfInstId": ospfv3VirtNbrIfInstId,
       "ospfv3VirtNbrAddressType": ospfv3VirtNbrAddressType,
       "ospfv3VirtNbrAddress": ospfv3VirtNbrAddress,
       "ospfv3VirtNbrOptions": ospfv3VirtNbrOptions,
       "ospfv3VirtNbrState": ospfv3VirtNbrState,
       "ospfv3VirtNbrEvents": ospfv3VirtNbrEvents,
       "ospfv3VirtNbrLsRetransQLen": ospfv3VirtNbrLsRetransQLen,
       "ospfv3VirtNbrHelloSuppressed": ospfv3VirtNbrHelloSuppressed,
       "ospfv3VirtNbrIfId": ospfv3VirtNbrIfId,
       "ospfv3VirtNbrRestartHelperStatus": ospfv3VirtNbrRestartHelperStatus,
       "ospfv3VirtNbrRestartHelperAge": ospfv3VirtNbrRestartHelperAge,
       "ospfv3VirtNbrRestartHelperExitReason": ospfv3VirtNbrRestartHelperExitReason,
       "ospfv3AreaAggregateTable": ospfv3AreaAggregateTable,
       "ospfv3AreaAggregateEntry": ospfv3AreaAggregateEntry,
       "ospfv3AreaAggregateAreaID": ospfv3AreaAggregateAreaID,
       "ospfv3AreaAggregateAreaLsdbType": ospfv3AreaAggregateAreaLsdbType,
       "ospfv3AreaAggregatePrefixType": ospfv3AreaAggregatePrefixType,
       "ospfv3AreaAggregatePrefix": ospfv3AreaAggregatePrefix,
       "ospfv3AreaAggregatePrefixLength": ospfv3AreaAggregatePrefixLength,
       "ospfv3AreaAggregateRowStatus": ospfv3AreaAggregateRowStatus,
       "ospfv3AreaAggregateEffect": ospfv3AreaAggregateEffect,
       "ospfv3AreaAggregateRouteTag": ospfv3AreaAggregateRouteTag,
       "ospfv3VirtLinkLsdbTable": ospfv3VirtLinkLsdbTable,
       "ospfv3VirtLinkLsdbEntry": ospfv3VirtLinkLsdbEntry,
       "ospfv3VirtLinkLsdbIfAreaId": ospfv3VirtLinkLsdbIfAreaId,
       "ospfv3VirtLinkLsdbIfNeighbor": ospfv3VirtLinkLsdbIfNeighbor,
       "ospfv3VirtLinkLsdbType": ospfv3VirtLinkLsdbType,
       "ospfv3VirtLinkLsdbRouterId": ospfv3VirtLinkLsdbRouterId,
       "ospfv3VirtLinkLsdbLsid": ospfv3VirtLinkLsdbLsid,
       "ospfv3VirtLinkLsdbSequence": ospfv3VirtLinkLsdbSequence,
       "ospfv3VirtLinkLsdbAge": ospfv3VirtLinkLsdbAge,
       "ospfv3VirtLinkLsdbChecksum": ospfv3VirtLinkLsdbChecksum,
       "ospfv3VirtLinkLsdbAdvertisement": ospfv3VirtLinkLsdbAdvertisement,
       "ospfv3VirtLinkLsdbTypeKnown": ospfv3VirtLinkLsdbTypeKnown,
       "ospfv3NotificationEntry": ospfv3NotificationEntry,
       "ospfv3ConfigErrorType": ospfv3ConfigErrorType,
       "ospfv3PacketType": ospfv3PacketType,
       "ospfv3PacketSrc": ospfv3PacketSrc,
       "ospfv3Conformance": ospfv3Conformance,
       "ospfv3Groups": ospfv3Groups,
       "ospfv3BasicGroup": ospfv3BasicGroup,
       "ospfv3AreaGroup": ospfv3AreaGroup,
       "ospfv3AsLsdbGroup": ospfv3AsLsdbGroup,
       "ospfv3AreaLsdbGroup": ospfv3AreaLsdbGroup,
       "ospfv3LinkLsdbGroup": ospfv3LinkLsdbGroup,
       "ospfv3HostGroup": ospfv3HostGroup,
       "ospfv3IfGroup": ospfv3IfGroup,
       "ospfv3VirtIfGroup": ospfv3VirtIfGroup,
       "ospfv3NbrGroup": ospfv3NbrGroup,
       "ospfv3CfgNbrGroup": ospfv3CfgNbrGroup,
       "ospfv3VirtNbrGroup": ospfv3VirtNbrGroup,
       "ospfv3AreaAggregateGroup": ospfv3AreaAggregateGroup,
       "ospfv3VirtLinkLsdbGroup": ospfv3VirtLinkLsdbGroup,
       "ospfv3NotificationObjectGroup": ospfv3NotificationObjectGroup,
       "ospfv3NotificationGroup": ospfv3NotificationGroup,
       "ospfv3Compliances": ospfv3Compliances,
       "ospfv3FullCompliance": ospfv3FullCompliance,
       "ospfv3ReadOnlyCompliance": ospfv3ReadOnlyCompliance}
)
