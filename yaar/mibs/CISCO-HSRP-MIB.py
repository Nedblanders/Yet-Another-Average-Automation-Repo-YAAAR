# SNMP MIB module (CISCO-HSRP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HSRP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:31:11 2026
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
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoHsrpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106)
)
if mibBuilder.loadTexts:
    ciscoHsrpMIB.setRevisions(
        ("2010-09-06 00:00",
         "2005-12-20 00:00",
         "1998-08-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoHsrpMIB.setLastUpdated("201009060000Z")
if mibBuilder.loadTexts:
    ciscoHsrpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHsrpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-hsrp@cisco.com")
if mibBuilder.loadTexts:
    ciscoHsrpMIB.setDescription("The MIB module provides a means to monitor and configure the Cisco IOS proprietary Hot Standby Router Protocol (HSRP). Cisco HSRP protocol is defined in RFC2281. Terminology: HSRP is a protocol used amoung a group of routers for the purpose of selecting an 'active router' and a 'standby router'. An 'active router' is the router of choice for routing packets. A 'standby router' is a router that takes over the routing duties when an active router fails, or when preset conditions have been met. An 'HSRP group' or a 'standby group' is a set of routers which communicate using HSRP. An HSRP group has a group MAC address and a group Virtual IP address. These are the designated addresses. The active router assumes (i.e. inherits) these group addresses. 'Hello' messages are sent to indicate that a router is running and is capable of becoming the active or standby router. 'Hellotime' is the interval between successive HSRP Hello messages from a given router. 'Holdtime' is the interval between the receipt of a Hello message and the presumption that the sending router has failed.")


# Types definitions


# TEXTUAL-CONVENTIONS



class HsrpState(TextualConvention, Integer32):
    status = "current"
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
        *(("initial", 1),
          ("learn", 2),
          ("listen", 3),
          ("speak", 4),
          ("standby", 5),
          ("active", 6))
    )

    if mibBuilder.loadTexts:
        description = "The current state of the HSRP protocol for a given HSRP group entry."


# MIB Managed Objects in the order of their OIDs

_CiscoHsrpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoHsrpMIBObjects = _CiscoHsrpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1)
)
_CHsrpGlobalConfig_ObjectIdentity = ObjectIdentity
cHsrpGlobalConfig = _CHsrpGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 1)
)


class _CHsrpConfigTimeout_Type(Unsigned32):
    """Custom type cHsrpConfigTimeout based on Unsigned32"""
    defaultValue = 5

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 60),
    )


_CHsrpConfigTimeout_Type.__name__ = "Unsigned32"
_CHsrpConfigTimeout_Object = MibScalar
cHsrpConfigTimeout = _CHsrpConfigTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 1, 1),
    _CHsrpConfigTimeout_Type()
)
cHsrpConfigTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cHsrpConfigTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpConfigTimeout.setUnits("minutes")
if mibBuilder.loadTexts:
    cHsrpConfigTimeout.setDescription("The amount of time in minutes a row in cHsrpGrpTable can remain in a state other than active before being timed out.")
_CHsrpGroup_ObjectIdentity = ObjectIdentity
cHsrpGroup = _CHsrpGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2)
)
_CHsrpGrpTable_Object = MibTable
cHsrpGrpTable = _CHsrpGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cHsrpGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpTable.setDescription("A table containing information on each HSRP group for each interface.")
_CHsrpGrpEntry_Object = MibTableRow
cHsrpGrpEntry = _CHsrpGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1)
)
cHsrpGrpEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-HSRP-MIB", "cHsrpGrpNumber"),
)
if mibBuilder.loadTexts:
    cHsrpGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpEntry.setDescription("Information about an HSRP group. Management applications use cHsrpGrpRowStatus to control entry modification, creation and deletion. Setting cHsrpGrpRowStatus to 'active' causes the router to communicate using HSRP. The value of cHsrpGrpRowStatus may be set to 'destroy' at any time. Entries may not be created via SNMP without explicitly setting cHsrpGrpRowStatus to either 'createAndGo' or 'createAndWait'. Entries can be created and modified via the management protocol or by the device's local management interface. A management application wishing to create an entry should choose the ifIndex of the interface which is to be added as part of an HSRP group. Also, a cHsrpGrpNumber should be chosen. A group number is unique only amongst the groups on a particular interface. The value of the group number appears in packets which are transmitted and received on a LAN segment to which the router is connected. The application must select the group number as explained in the description for cHsrpGrpNumber. If the row is not active, and a local management interface command modifies that row, the row may transition to active state. A row which is not in active state will timeout after a configurable period (five minutes by default). This timeout period can be changed by setting cHsrpConfigTimeout.")


class _CHsrpGrpNumber_Type(Unsigned32):
    """Custom type cHsrpGrpNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CHsrpGrpNumber_Type.__name__ = "Unsigned32"
_CHsrpGrpNumber_Object = MibTableColumn
cHsrpGrpNumber = _CHsrpGrpNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 1),
    _CHsrpGrpNumber_Type()
)
cHsrpGrpNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cHsrpGrpNumber.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpNumber.setDescription("This object along with the ifIndex of a particular interface uniquely identifies an HSRP group. Group numbers 0,1 and 2 are the only valid group numbers for TokenRing interfaces. For other media types, numbers range from 0 to 255. Each interface has its own set of group numbers. There's no relationship between the groups configured on different interfaces. Using a group number on one interface doesn't preclude using the same group number on a different interface. For example, there can be a group 1 on an Ethernet and a group 1 on Token Ring. More details can be found from RFC 2281.")


class _CHsrpGrpAuth_Type(DisplayString):
    """Custom type cHsrpGrpAuth based on DisplayString"""
    defaultValue = OctetString("cisco")

    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 8),
    )


_CHsrpGrpAuth_Type.__name__ = "DisplayString"
_CHsrpGrpAuth_Object = MibTableColumn
cHsrpGrpAuth = _CHsrpGrpAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 2),
    _CHsrpGrpAuth_Type()
)
cHsrpGrpAuth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpAuth.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpAuth.setDescription("This is an unencrypted authentication string which is carried in all HSRP messages. An authentication string mismatch prevents a router interface from learning the designated IP address or HSRP timer values from other HSRP-enabled routers with the same group number. The function of this object is not to supply any sort of security-like authentication but rather to confirm that what's happening is what's intended. In other words, this is meant for sanity checking only.")


class _CHsrpGrpPriority_Type(Unsigned32):
    """Custom type cHsrpGrpPriority based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CHsrpGrpPriority_Type.__name__ = "Unsigned32"
_CHsrpGrpPriority_Object = MibTableColumn
cHsrpGrpPriority = _CHsrpGrpPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 3),
    _CHsrpGrpPriority_Type()
)
cHsrpGrpPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpPriority.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpPriority.setDescription("The cHsrpGrpPriority helps to select the active and the standby routers. The router with the highest priority is selected as the active router. In the priority range of 0 to 255, 0 is the lowest priority and 255 is the highest priority. If two (or more) routers in a group have the same priority, the one with the highest ip address of the interface is the active router. When the active router fails to send a Hello message within a configurable period of time, the standby router with the highest priority becomes the active router. A router with highest priority will only attempt to overthrow a lower priority active router if it is configured to preempt. But, if there is more than one router which is not active, the highest priority non-active router becomes the standby router.")


class _CHsrpGrpPreempt_Type(TruthValue):
    """Custom type cHsrpGrpPreempt based on TruthValue"""
    defaultValue = 2


_CHsrpGrpPreempt_Type.__name__ = "TruthValue"
_CHsrpGrpPreempt_Object = MibTableColumn
cHsrpGrpPreempt = _CHsrpGrpPreempt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 4),
    _CHsrpGrpPreempt_Type()
)
cHsrpGrpPreempt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpPreempt.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpPreempt.setDescription("This object, if TRUE, indicates that the current router should attempt to overthrow a lower priority active router and attempt to become the active router. If this object is FALSE, the router will become the active router only if there is no such router (or if an active router fails).")


class _CHsrpGrpPreemptDelay_Type(Unsigned32):
    """Custom type cHsrpGrpPreemptDelay based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600),
    )


_CHsrpGrpPreemptDelay_Type.__name__ = "Unsigned32"
_CHsrpGrpPreemptDelay_Object = MibTableColumn
cHsrpGrpPreemptDelay = _CHsrpGrpPreemptDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 5),
    _CHsrpGrpPreemptDelay_Type()
)
cHsrpGrpPreemptDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpPreemptDelay.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpPreemptDelay.setUnits("seconds")
if mibBuilder.loadTexts:
    cHsrpGrpPreemptDelay.setDescription("This delay is the time difference between a router power up and the time it can actually start preempting the currently active router. When a router first comes up, it doesn't have a complete routing table. If it's configured to preempt, then it will become the Active router, but it will not be able to provide adequate routing services. The solution to this is to allow for a configurable delay before the router actually preempts the currently active router.")
_CHsrpGrpUseConfiguredTimers_Type = TruthValue
_CHsrpGrpUseConfiguredTimers_Object = MibTableColumn
cHsrpGrpUseConfiguredTimers = _CHsrpGrpUseConfiguredTimers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 6),
    _CHsrpGrpUseConfiguredTimers_Type()
)
cHsrpGrpUseConfiguredTimers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpUseConfiguredTimers.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpUseConfiguredTimers.setDescription("HSRP routers learn a group's Hellotime or Holdtime from hello messages. The Hellotime is used to determine the frequency of generating hello messages when this router becomes the active or standby router. The Holdtime is the interval between the receipt of a Hello message and the presumption that the sending router has failed. If this object is TRUE, the cHsrpGrpConfiguredHelloTime and cHsrpGrpConfiguredHoldTime will be used. If it is FALSE, the Hellotime and Holdtime values are learned.")


class _CHsrpGrpConfiguredHelloTime_Type(Unsigned32):
    """Custom type cHsrpGrpConfiguredHelloTime based on Unsigned32"""
    defaultValue = 3000


_CHsrpGrpConfiguredHelloTime_Type.__name__ = "Unsigned32"
_CHsrpGrpConfiguredHelloTime_Object = MibTableColumn
cHsrpGrpConfiguredHelloTime = _CHsrpGrpConfiguredHelloTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 7),
    _CHsrpGrpConfiguredHelloTime_Type()
)
cHsrpGrpConfiguredHelloTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpConfiguredHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpConfiguredHelloTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cHsrpGrpConfiguredHelloTime.setDescription("If cHsrpGrpUseConfiguredTimers is true, cHsrpGrpConfiguredHelloTime is used when this router is an active router. Otherwise, the Hellotime learned from the current active router is used. All routers on a particular LAN segment must use the same Hellotime.")


class _CHsrpGrpConfiguredHoldTime_Type(Unsigned32):
    """Custom type cHsrpGrpConfiguredHoldTime based on Unsigned32"""
    defaultValue = 10000


_CHsrpGrpConfiguredHoldTime_Type.__name__ = "Unsigned32"
_CHsrpGrpConfiguredHoldTime_Object = MibTableColumn
cHsrpGrpConfiguredHoldTime = _CHsrpGrpConfiguredHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 8),
    _CHsrpGrpConfiguredHoldTime_Type()
)
cHsrpGrpConfiguredHoldTime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpConfiguredHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpConfiguredHoldTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cHsrpGrpConfiguredHoldTime.setDescription("If cHsrpGrpUseConfiguredTimers is true, cHsrpGrpConfiguredHoldTime is used when this router is an active router. Otherwise, the Holdtime learned from the current active router is used. All routers on a particular LAN segment should use the same Holdtime. Also, the Holdtime should be at least three times the value of the Hellotime and must be greater than the Hellotime.")


class _CHsrpGrpLearnedHelloTime_Type(Unsigned32):
    """Custom type cHsrpGrpLearnedHelloTime based on Unsigned32"""
    defaultValue = 3000


_CHsrpGrpLearnedHelloTime_Type.__name__ = "Unsigned32"
_CHsrpGrpLearnedHelloTime_Object = MibTableColumn
cHsrpGrpLearnedHelloTime = _CHsrpGrpLearnedHelloTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 9),
    _CHsrpGrpLearnedHelloTime_Type()
)
cHsrpGrpLearnedHelloTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpLearnedHelloTime.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpLearnedHelloTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cHsrpGrpLearnedHelloTime.setDescription("If the Hellotime is not configured on a router, it can be learned from the Hello messages from active router, provided the Hello message is authenticated. If the Hellotime is not learned from a Hello message from the active router and it is not manually configured, a default value of 3 seconds is recommended.")


class _CHsrpGrpLearnedHoldTime_Type(Unsigned32):
    """Custom type cHsrpGrpLearnedHoldTime based on Unsigned32"""
    defaultValue = 10000


_CHsrpGrpLearnedHoldTime_Type.__name__ = "Unsigned32"
_CHsrpGrpLearnedHoldTime_Object = MibTableColumn
cHsrpGrpLearnedHoldTime = _CHsrpGrpLearnedHoldTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 10),
    _CHsrpGrpLearnedHoldTime_Type()
)
cHsrpGrpLearnedHoldTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpLearnedHoldTime.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpLearnedHoldTime.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cHsrpGrpLearnedHoldTime.setDescription("If the Holdtime is not configured on a router, it can be learned from the Hello message from the active router. Holdtime should be learned only if the Hello message is authenticated. If the Holdtime is not learned and it is not manually configured, a default value of 10 seconds is recommended.")


class _CHsrpGrpVirtualIpAddr_Type(IpAddress):
    """Custom type cHsrpGrpVirtualIpAddr based on IpAddress"""
    defaultHexValue = "00000000"


_CHsrpGrpVirtualIpAddr_Type.__name__ = "IpAddress"
_CHsrpGrpVirtualIpAddr_Object = MibTableColumn
cHsrpGrpVirtualIpAddr = _CHsrpGrpVirtualIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 11),
    _CHsrpGrpVirtualIpAddr_Type()
)
cHsrpGrpVirtualIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpVirtualIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpVirtualIpAddr.setDescription("This is the primary virtual IP address used by this group. If this address is configured (i.e a non zero ip address), this value is used. Otherwise, the agent will attempt to discover the virtual address through a discovery process (which scans the hello messages).")
_CHsrpGrpUseConfigVirtualIpAddr_Type = TruthValue
_CHsrpGrpUseConfigVirtualIpAddr_Object = MibTableColumn
cHsrpGrpUseConfigVirtualIpAddr = _CHsrpGrpUseConfigVirtualIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 12),
    _CHsrpGrpUseConfigVirtualIpAddr_Type()
)
cHsrpGrpUseConfigVirtualIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpUseConfigVirtualIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpUseConfigVirtualIpAddr.setDescription("If this object is TRUE, cHsrpGrpVirtualIpAddr was a configured one. Otherwise, it indicates that cHsrpGrpVirtualIpAddr was a learned one.")
_CHsrpGrpActiveRouter_Type = IpAddress
_CHsrpGrpActiveRouter_Object = MibTableColumn
cHsrpGrpActiveRouter = _CHsrpGrpActiveRouter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 13),
    _CHsrpGrpActiveRouter_Type()
)
cHsrpGrpActiveRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpActiveRouter.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpActiveRouter.setDescription("Ip Address of the currently active router for this group.")
_CHsrpGrpStandbyRouter_Type = IpAddress
_CHsrpGrpStandbyRouter_Object = MibTableColumn
cHsrpGrpStandbyRouter = _CHsrpGrpStandbyRouter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 14),
    _CHsrpGrpStandbyRouter_Type()
)
cHsrpGrpStandbyRouter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpStandbyRouter.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpStandbyRouter.setDescription("Ip Address of the currently standby router for this group.")
_CHsrpGrpStandbyState_Type = HsrpState
_CHsrpGrpStandbyState_Object = MibTableColumn
cHsrpGrpStandbyState = _CHsrpGrpStandbyState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 15),
    _CHsrpGrpStandbyState_Type()
)
cHsrpGrpStandbyState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpStandbyState.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpStandbyState.setDescription("The current HSRP state of this group on this interface.")
_CHsrpGrpVirtualMacAddr_Type = MacAddress
_CHsrpGrpVirtualMacAddr_Object = MibTableColumn
cHsrpGrpVirtualMacAddr = _CHsrpGrpVirtualMacAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 16),
    _CHsrpGrpVirtualMacAddr_Type()
)
cHsrpGrpVirtualMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cHsrpGrpVirtualMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpVirtualMacAddr.setDescription("Mac Addresses used are as specified in RFC 2281. For ethernet and fddi interfaces, a MAC address will be in the range 00:00:0c:07:ac:00 through 00:00:0c:07:ac:ff. The last octet is the hexadecimal equivalent of cHsrpGrpNumber (0-255). Some Ethernet and FDDI interfaces allow a unicast MAC address for each HSRP group. Certain Ethernet chipsets(LANCE Ethernet, VGANYLAN and QUICC Ethernet) only support a single Unicast Mac Address. In this case, only one HSRP group is allowed. For TokenRing interfaces, the following three MAC addresses are permitted (functional addresses): C0:00:00:01:00:00 C0:00:00:02:00:00 C0:00:00:04:00:00.")
_CHsrpGrpEntryRowStatus_Type = RowStatus
_CHsrpGrpEntryRowStatus_Object = MibTableColumn
cHsrpGrpEntryRowStatus = _CHsrpGrpEntryRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 17),
    _CHsrpGrpEntryRowStatus_Type()
)
cHsrpGrpEntryRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpEntryRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpEntryRowStatus.setDescription("The control that allows modification, creation, and deletion of entries. For detailed rules see the DESCRIPTION for cHsrpGrpEntry.")


class _CHsrpGrpIpNone_Type(TruthValue):
    """Custom type cHsrpGrpIpNone based on TruthValue"""
    defaultValue = 2


_CHsrpGrpIpNone_Type.__name__ = "TruthValue"
_CHsrpGrpIpNone_Object = MibTableColumn
cHsrpGrpIpNone = _CHsrpGrpIpNone_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 1, 2, 1, 1, 18),
    _CHsrpGrpIpNone_Type()
)
cHsrpGrpIpNone.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cHsrpGrpIpNone.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpIpNone.setDescription("This object specifies the disable HSRP IPv4 virtual IP address.")
_CHsrpMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cHsrpMIBNotificationPrefix = _CHsrpMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 2)
)
_CHsrpMIBNotifications_ObjectIdentity = ObjectIdentity
cHsrpMIBNotifications = _CHsrpMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 2, 0)
)
_CHsrpConformance_ObjectIdentity = ObjectIdentity
cHsrpConformance = _CHsrpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3)
)
_CHsrpCompliances_ObjectIdentity = ObjectIdentity
cHsrpCompliances = _CHsrpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 1)
)
_CHsrpComplianceGroups_ObjectIdentity = ObjectIdentity
cHsrpComplianceGroups = _CHsrpComplianceGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 2)
)

# Managed Objects groups

cHsrpConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 2, 1)
)
cHsrpConfigGroup.setObjects(
    ("CISCO-HSRP-MIB", "cHsrpConfigTimeout")
)
if mibBuilder.loadTexts:
    cHsrpConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpConfigGroup.setDescription("The collection of objects used to set global configuration objects for the HSRP MIB.")

cHsrpGrpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 2, 2)
)
cHsrpGrpGroup.setObjects(
      *(("CISCO-HSRP-MIB", "cHsrpGrpAuth"),
        ("CISCO-HSRP-MIB", "cHsrpGrpPriority"),
        ("CISCO-HSRP-MIB", "cHsrpGrpPreempt"),
        ("CISCO-HSRP-MIB", "cHsrpGrpPreemptDelay"),
        ("CISCO-HSRP-MIB", "cHsrpGrpUseConfiguredTimers"),
        ("CISCO-HSRP-MIB", "cHsrpGrpConfiguredHelloTime"),
        ("CISCO-HSRP-MIB", "cHsrpGrpConfiguredHoldTime"),
        ("CISCO-HSRP-MIB", "cHsrpGrpLearnedHelloTime"),
        ("CISCO-HSRP-MIB", "cHsrpGrpLearnedHoldTime"),
        ("CISCO-HSRP-MIB", "cHsrpGrpVirtualIpAddr"),
        ("CISCO-HSRP-MIB", "cHsrpGrpUseConfigVirtualIpAddr"),
        ("CISCO-HSRP-MIB", "cHsrpGrpActiveRouter"),
        ("CISCO-HSRP-MIB", "cHsrpGrpStandbyRouter"),
        ("CISCO-HSRP-MIB", "cHsrpGrpStandbyState"),
        ("CISCO-HSRP-MIB", "cHsrpGrpVirtualMacAddr"),
        ("CISCO-HSRP-MIB", "cHsrpGrpEntryRowStatus"))
)
if mibBuilder.loadTexts:
    cHsrpGrpGroup.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpGroup.setDescription("The collection of objects used to add, delete and retrieve information about HSRP groups.")

cHsrpGrpGroupSup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 2, 4)
)
cHsrpGrpGroupSup.setObjects(
    ("CISCO-HSRP-MIB", "cHsrpGrpIpNone")
)
if mibBuilder.loadTexts:
    cHsrpGrpGroupSup.setStatus("current")
if mibBuilder.loadTexts:
    cHsrpGrpGroupSup.setDescription("The collection of objects used to add, delete and retrieve information about HSRP groups.")


# Notification objects

cHsrpStateChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 2, 0, 1)
)
cHsrpStateChange.setObjects(
    ("CISCO-HSRP-MIB", "cHsrpGrpStandbyState")
)
if mibBuilder.loadTexts:
    cHsrpStateChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHsrpStateChange.setDescription("A cHsrpStateChange notification is sent when a cHsrpGrpStandbyState transitions to either active or standby state, or leaves active or standby state. There will be only one notification issued when the state change is from standby to active and vice versa.")


# Notifications groups

cHsrpNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 2, 3)
)
cHsrpNotificationsGroup.setObjects(
    ("CISCO-HSRP-MIB", "cHsrpStateChange")
)
if mibBuilder.loadTexts:
    cHsrpNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHsrpNotificationsGroup.setDescription("The collection of notifications used to indicate HSRP state information.")


# Agent capabilities


# Module compliance

cHsrpCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 1, 1)
)
cHsrpCompliance.setObjects(
      *(("CISCO-HSRP-MIB", "cHsrpConfigGroup"),
        ("CISCO-HSRP-MIB", "cHsrpGrpGroup"))
)
if mibBuilder.loadTexts:
    cHsrpCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cHsrpCompliance.setDescription("The compliance statement for all hosts implementing the CISCO-HSRP-MIB.")

cHsrpComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 1, 2)
)
cHsrpComplianceRev1.setObjects(
      *(("CISCO-HSRP-MIB", "cHsrpConfigGroup"),
        ("CISCO-HSRP-MIB", "cHsrpGrpGroup"),
        ("CISCO-HSRP-MIB", "cHsrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cHsrpComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cHsrpComplianceRev1.setDescription("The object group is deprecated by the cHsrpComplianceRev2")

cHsrpComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 106, 3, 1, 3)
)
cHsrpComplianceRev2.setObjects(
      *(("CISCO-HSRP-MIB", "cHsrpConfigGroup"),
        ("CISCO-HSRP-MIB", "cHsrpGrpGroup"),
        ("CISCO-HSRP-MIB", "cHsrpGrpGroupSup"),
        ("CISCO-HSRP-MIB", "cHsrpNotificationsGroup"))
)
if mibBuilder.loadTexts:
    cHsrpComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cHsrpComplianceRev2.setDescription("The compliance statement for all hosts implementing the CISCO-HSRP-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HSRP-MIB",
    **{"HsrpState": HsrpState,
       "ciscoHsrpMIB": ciscoHsrpMIB,
       "ciscoHsrpMIBObjects": ciscoHsrpMIBObjects,
       "cHsrpGlobalConfig": cHsrpGlobalConfig,
       "cHsrpConfigTimeout": cHsrpConfigTimeout,
       "cHsrpGroup": cHsrpGroup,
       "cHsrpGrpTable": cHsrpGrpTable,
       "cHsrpGrpEntry": cHsrpGrpEntry,
       "cHsrpGrpNumber": cHsrpGrpNumber,
       "cHsrpGrpAuth": cHsrpGrpAuth,
       "cHsrpGrpPriority": cHsrpGrpPriority,
       "cHsrpGrpPreempt": cHsrpGrpPreempt,
       "cHsrpGrpPreemptDelay": cHsrpGrpPreemptDelay,
       "cHsrpGrpUseConfiguredTimers": cHsrpGrpUseConfiguredTimers,
       "cHsrpGrpConfiguredHelloTime": cHsrpGrpConfiguredHelloTime,
       "cHsrpGrpConfiguredHoldTime": cHsrpGrpConfiguredHoldTime,
       "cHsrpGrpLearnedHelloTime": cHsrpGrpLearnedHelloTime,
       "cHsrpGrpLearnedHoldTime": cHsrpGrpLearnedHoldTime,
       "cHsrpGrpVirtualIpAddr": cHsrpGrpVirtualIpAddr,
       "cHsrpGrpUseConfigVirtualIpAddr": cHsrpGrpUseConfigVirtualIpAddr,
       "cHsrpGrpActiveRouter": cHsrpGrpActiveRouter,
       "cHsrpGrpStandbyRouter": cHsrpGrpStandbyRouter,
       "cHsrpGrpStandbyState": cHsrpGrpStandbyState,
       "cHsrpGrpVirtualMacAddr": cHsrpGrpVirtualMacAddr,
       "cHsrpGrpEntryRowStatus": cHsrpGrpEntryRowStatus,
       "cHsrpGrpIpNone": cHsrpGrpIpNone,
       "cHsrpMIBNotificationPrefix": cHsrpMIBNotificationPrefix,
       "cHsrpMIBNotifications": cHsrpMIBNotifications,
       "cHsrpStateChange": cHsrpStateChange,
       "cHsrpConformance": cHsrpConformance,
       "cHsrpCompliances": cHsrpCompliances,
       "cHsrpCompliance": cHsrpCompliance,
       "cHsrpComplianceRev1": cHsrpComplianceRev1,
       "cHsrpComplianceRev2": cHsrpComplianceRev2,
       "cHsrpComplianceGroups": cHsrpComplianceGroups,
       "cHsrpConfigGroup": cHsrpConfigGroup,
       "cHsrpGrpGroup": cHsrpGrpGroup,
       "cHsrpNotificationsGroup": cHsrpNotificationsGroup,
       "cHsrpGrpGroupSup": cHsrpGrpGroupSup}
)
