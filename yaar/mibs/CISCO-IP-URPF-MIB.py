# SNMP MIB module (CISCO-IP-URPF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-URPF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:14:15 2026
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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpUrpfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451)
)
if mibBuilder.loadTexts:
    ciscoIpUrpfMIB.setRevisions(
        ("2011-12-29 00:00",
         "2004-11-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIpUrpfMIB.setLastUpdated("201112290000Z")
if mibBuilder.loadTexts:
    ciscoIpUrpfMIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoIpUrpfMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-cef@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpUrpfMIB.setDescription("Unicast Reverse Path Forwarding (URPF) is a function that checks the validity of the source address of IP packets received on an interface. This in an attempt to prevent Denial of Service attacks based on IP address spoofing. URPF checks validity of a source address by determining whether the packet would be successfully routed as a destination address. Based on configuration, the check made can be for existence of any route for the address, or more strictly for a route out the interface on which the packet was received by the device. When a violating packet is detected, it can be dropped. This MIB allows detection of spoofingevents.")


# Types definitions


# TEXTUAL-CONVENTIONS



class UnicastRpfType(TextualConvention, Integer32):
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
        *(("strict", 1),
          ("loose", 2),
          ("disabled", 3))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value describing the type of unicast Reverse Path Forwarding (RPF) a system applies to traffic received on an interface. UnicastRpfTypes 'strict' and 'loose' RPF methods are defined in RFC3704. 'disabled' The system does not perform unicast RPF on packets received by the interface. 'strict' The system performs strict unicast RPF on packets received by the interface. 'loose' The system performs loose unicast RPF on packets received by the interface."
    if mibBuilder.loadTexts:
        reference = "RFC3704 (http://tools.ietf.org/html/rfc3704)"


class UnicastRpfOptions(TextualConvention, Bits):
    status = "current"
    namedValues = NamedValues(
        *(("allowDefault", 0),
          ("allowSelfPing", 1))
    )
    if mibBuilder.loadTexts:
        description = "A bit string describing unicast Reverse Path Forwarding (RPF) options: 'allowDefault' Allows the use of the default route for RPF verification. 'allowSelfPing' Allows a router to ping its own interface or interfaces."


# MIB Managed Objects in the order of their OIDs

_CiscoIpUrpfMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIpUrpfMIBNotifs = _CiscoIpUrpfMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 0)
)
_CiscoIpUrpfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpUrpfMIBObjects = _CiscoIpUrpfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1)
)
_CipUrpfScalar_ObjectIdentity = ObjectIdentity
cipUrpfScalar = _CipUrpfScalar_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 1)
)


class _CipUrpfDropRateWindow_Type(Integer32):
    """Custom type cipUrpfDropRateWindow based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CipUrpfDropRateWindow_Type.__name__ = "Integer32"
_CipUrpfDropRateWindow_Object = MibScalar
cipUrpfDropRateWindow = _CipUrpfDropRateWindow_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 1, 1),
    _CipUrpfDropRateWindow_Type()
)
cipUrpfDropRateWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipUrpfDropRateWindow.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfDropRateWindow.setUnits("seconds")
if mibBuilder.loadTexts:
    cipUrpfDropRateWindow.setDescription("The window of time in the recent past over which the drop count used in the drop rate computation is collected. This global value applies for the computation of all URPF rates, global and per-interface. Once the period over which computations have been performed exceeds cipUrpfDropRateWindow, every time a computation is performed, the window slides up to end at the current time and start at cipUrpfDropRateWindow seconds before. The cipUrpfDropRateWindow must be greater than or equal to the interval between computations (cipUrpfComputeInterval). Since the agent must save the drop count values for each compute interval in order to slide the window, the number of counts saved is the quotient of cipUrpfDropRateWindow divided by cipUrpfComputeInterval.")


class _CipUrpfComputeInterval_Type(Integer32):
    """Custom type cipUrpfComputeInterval based on Integer32"""
    defaultValue = 30

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 120),
    )


_CipUrpfComputeInterval_Type.__name__ = "Integer32"
_CipUrpfComputeInterval_Object = MibScalar
cipUrpfComputeInterval = _CipUrpfComputeInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 1, 2),
    _CipUrpfComputeInterval_Type()
)
cipUrpfComputeInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipUrpfComputeInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfComputeInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cipUrpfComputeInterval.setDescription("The time between rate computations. This global value applies for the computation of all URPF rates, global and per-interface. When the value of cipUrpfComputeInterval is changed, the interval in-progress proceeds as though the value had not changed. The change will apply to the length of subsequent intervals. The cipUrpfComputeInterval must be less than or equal to the cipUrpfDropRateWindow.")


class _CipUrpfDropNotifyHoldDownTime_Type(Integer32):
    """Custom type cipUrpfDropNotifyHoldDownTime based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CipUrpfDropNotifyHoldDownTime_Type.__name__ = "Integer32"
_CipUrpfDropNotifyHoldDownTime_Object = MibScalar
cipUrpfDropNotifyHoldDownTime = _CipUrpfDropNotifyHoldDownTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 1, 3),
    _CipUrpfDropNotifyHoldDownTime_Type()
)
cipUrpfDropNotifyHoldDownTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipUrpfDropNotifyHoldDownTime.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfDropNotifyHoldDownTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cipUrpfDropNotifyHoldDownTime.setDescription("The minimum time between issuance of cipUrpfIfDropRateNotify notifications for a particular interface and packet forwarding type. Notifications are generated for each interface and packet forwarding type that exceeds the drop-rate. When a Notify is sent because the drop-rate is exceeded for a particular interface and forwarding type, the time specified by this object is used to specify the minimum time that must elapse before another Notify can be sent for that interface and forwarding type. The time is specified globally but used individually.")
_CipUrpfStatistics_ObjectIdentity = ObjectIdentity
cipUrpfStatistics = _CipUrpfStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2)
)
_CipUrpfTable_Object = MibTable
cipUrpfTable = _CipUrpfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cipUrpfTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfTable.setDescription("This table contains summary information for the managed device on URPF dropping.")
_CipUrpfEntry_Object = MibTableRow
cipUrpfEntry = _CipUrpfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 1, 1)
)
cipUrpfEntry.setIndexNames(
    (0, "CISCO-IP-URPF-MIB", "cipUrpfIpVersion"),
)
if mibBuilder.loadTexts:
    cipUrpfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfEntry.setDescription("If the managed device supports URPF dropping, a row exists for each IP version type (v4 and v6). A row contains summary information on URPF dropping over the entire managed device.")


class _CipUrpfIpVersion_Type(Integer32):
    """Custom type cipUrpfIpVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipv4", 1),
          ("ipv6", 2))
    )


_CipUrpfIpVersion_Type.__name__ = "Integer32"
_CipUrpfIpVersion_Object = MibTableColumn
cipUrpfIpVersion = _CipUrpfIpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 1, 1, 1),
    _CipUrpfIpVersion_Type()
)
cipUrpfIpVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipUrpfIpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIpVersion.setDescription("Specifies the version of IP forwarding on an interface to which the table row URPF counts, rates, and configuration apply.")
_CipUrpfDrops_Type = Counter32
_CipUrpfDrops_Object = MibTableColumn
cipUrpfDrops = _CipUrpfDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 1, 1, 2),
    _CipUrpfDrops_Type()
)
cipUrpfDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cipUrpfDrops.setDescription("Sum of dropped IP version cipUrpfIpVersion packets failing a URPF check. This value is the sum of drops of packets received on all interfaces of the managed device.")
_CipUrpfDropRate_Type = Gauge32
_CipUrpfDropRate_Object = MibTableColumn
cipUrpfDropRate = _CipUrpfDropRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 1, 1, 3),
    _CipUrpfDropRate_Type()
)
cipUrpfDropRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfDropRate.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfDropRate.setUnits("packets per second")
if mibBuilder.loadTexts:
    cipUrpfDropRate.setDescription("The rate of packet drops of IP version cipUrpfIpVersion packets due to URPF for the managed device. The per-interface drop rate notification is issued on rates exceeding a limit (rising rate). This dropping may indicate an security attack on the network. To determine whether the attack/event is over, the NMS must consult the managed device. This object can be polled to determine the recent drop rate for the managed device as a whole, in addition to querying particular interface objects. This object is the average rate of dropping over the most recent window of time. The rate is computed by dividing the number of packets dropped over a window by the window time in seconds. The window time is specified by cipUrpfDropRateWindow. Each time the drop rate is computed, and at system startup, a snapshot is taken of the latest value of cipUrpfDrops. Subtracting from this the snapshot of cipUrpfDrops at the start of the current window of time gives the number of packets dropped. The drop rate is computed every cipUrpfComputeInterval seconds. As an example, let cipUrpfDropRateWindow be 300 seconds, and cipUrpfComputeInterval 30 seconds. Every 30 seconds, the drop count five minutes previous is subtracted from the current drop count, and the result is divided by 300 to arrive at the drop rate. At device start-up, until the device has been up more than cipUrpfDropRateWindow, when drop rate is computed, the value of cipUrpfDrops is divided by the time the device has been up. After the device has been up for cipUrpfDropRateWindow, when drop rate is computed, the number of packet drops counted from interval start time to the computation time is divided by cipUrpfDropRateWindow. Changes to cipUrpfDropRateWindow are not reflected in this object until the next computation time. The rate from the most recent computation is the value fetched until the subsequent computation is performed.")
_CipUrpfIfMonTable_Object = MibTable
cipUrpfIfMonTable = _CipUrpfIfMonTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cipUrpfIfMonTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfMonTable.setDescription("This table contains information on URPF dropping on an interface.")
_CipUrpfIfMonEntry_Object = MibTableRow
cipUrpfIfMonEntry = _CipUrpfIfMonEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2, 1)
)
cipUrpfIfMonEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IP-URPF-MIB", "cipUrpfIfIpVersion"),
)
if mibBuilder.loadTexts:
    cipUrpfIfMonEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfMonEntry.setDescription("If IPv4 packet forwarding is configured on an interface, and is configured to perform URPF checking, a row appears in this table with indices [ifIndex][ipv4]. If IPv4 packet forwarding is deconfigured, or URPF checking is deconfigured, the row disappears. If IPv6 packet forwarding is configured on an interface, and is configured to perform URPF checking, a row appears in the table with indices [ifIndex][ipv6]. If IPv6 packet forwarding is deconfigured, or URPF checking is deconfigured, the row disappears.")


class _CipUrpfIfIpVersion_Type(Integer32):
    """Custom type cipUrpfIfIpVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipv4", 1),
          ("ipv6", 2))
    )


_CipUrpfIfIpVersion_Type.__name__ = "Integer32"
_CipUrpfIfIpVersion_Object = MibTableColumn
cipUrpfIfIpVersion = _CipUrpfIfIpVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2, 1, 1),
    _CipUrpfIfIpVersion_Type()
)
cipUrpfIfIpVersion.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipUrpfIfIpVersion.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfIpVersion.setDescription("Specifies the version of IP forwarding on an interface to which the table row URPF counts, rates, and configuration apply.")
_CipUrpfIfDrops_Type = Counter32
_CipUrpfIfDrops_Object = MibTableColumn
cipUrpfIfDrops = _CipUrpfIfDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2, 1, 2),
    _CipUrpfIfDrops_Type()
)
cipUrpfIfDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cipUrpfIfDrops.setDescription("The number of IP packets of version cipUrpfIfIpVersion failing the URPF check and dropped by the managed device on a particular interface. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cipUrpfIfDiscontinuityTime.")
_CipUrpfIfSuppressedDrops_Type = Counter32
_CipUrpfIfSuppressedDrops_Object = MibTableColumn
cipUrpfIfSuppressedDrops = _CipUrpfIfSuppressedDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2, 1, 3),
    _CipUrpfIfSuppressedDrops_Type()
)
cipUrpfIfSuppressedDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfSuppressedDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfSuppressedDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cipUrpfIfSuppressedDrops.setDescription("The number of IP packets of version cipUrpfIfIpVersion failing the URPF check but given a reprieve and not dropped by the managed device. Depending on the device configuration and capabilities, the following cases may cause incrementing of the counter: - if the managed device is configured to allow self-pings and the managed device pings itself. - if the managed device is configured for loose URPF (if any interface has a route to the source), and the strict case fails while the loose case passes. - DHCP Request packets (src 0.0.0.0 dst 255.255.255.255) will pass after initially being marked for drop. - RIP routing on unnumbered interfaces will pass after initially being marked for drop. - multicast packets will pass after initially being marked for drop - ACL's can be applied to permit packets after initially being marked for drop. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cipUrpfIfDiscontinuityTime.")
_CipUrpfIfDropRate_Type = Gauge32
_CipUrpfIfDropRate_Object = MibTableColumn
cipUrpfIfDropRate = _CipUrpfIfDropRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2, 1, 4),
    _CipUrpfIfDropRate_Type()
)
cipUrpfIfDropRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfDropRate.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfDropRate.setUnits("packets/second")
if mibBuilder.loadTexts:
    cipUrpfIfDropRate.setDescription("The rate of packet drops of IP version cipUrpfIfIpVersion packets due to URPF on the interface. This object is the average rate of dropping over the most recent interval of time. The rate is computed by dividing the number of packets dropped over an interval by the interval time in seconds. Each time the drop rate is computed, and at system startup, a snapshot is taken of the latest value of cipUrpfIfDrops. Subtracting from this the snapshot of cipUrpfIfDrops at the start of the current interval of time gives the number of packets dropped. The drop rate is computed every cipUrpfComputeInterval seconds. When drop rate is computed, if time since the creation of a row in cipUrpfIfMonTable is less than cipUrpfDropRateWindow, the value of cipUrpfIfDrops is divided by the time since row was created. After the row has been in existence for cipUrpfDropRateWindow, when drop rate is computed, the number of packet drops counted on the interface from interval start time to the computation time is divided by cipUrpfDropRateWindow. Changes to cipUrpfDropRateWindow are not reflected in this object until the next computation time. The rate from the most recent computation is the value fetched until the subsequent computation is performed.")
_CipUrpfIfDiscontinuityTime_Type = TimeStamp
_CipUrpfIfDiscontinuityTime_Object = MibTableColumn
cipUrpfIfDiscontinuityTime = _CipUrpfIfDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 2, 1, 5),
    _CipUrpfIfDiscontinuityTime_Type()
)
cipUrpfIfDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which this interface's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a value of zero.")
_CipUrpfVrfIfTable_Object = MibTable
cipUrpfVrfIfTable = _CipUrpfVrfIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cipUrpfVrfIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfIfTable.setDescription("This table contains statistics information for interfaces performing URPF using VRF table to determine reachability.")
_CipUrpfVrfIfEntry_Object = MibTableRow
cipUrpfVrfIfEntry = _CipUrpfVrfIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 3, 1)
)
cipUrpfVrfIfEntry.setIndexNames(
    (0, "CISCO-IP-URPF-MIB", "cipUrpfVrfName"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cipUrpfVrfIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfIfEntry.setDescription("An entry exists for a VRF and interface if and only if the VRF associated with the interface is configured to perform IP URPF checking using the routing table for the VRF.")
_CipUrpfVrfIfDrops_Type = Counter32
_CipUrpfVrfIfDrops_Object = MibTableColumn
cipUrpfVrfIfDrops = _CipUrpfVrfIfDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 3, 1, 2),
    _CipUrpfVrfIfDrops_Type()
)
cipUrpfVrfIfDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfVrfIfDrops.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfIfDrops.setUnits("packets")
if mibBuilder.loadTexts:
    cipUrpfVrfIfDrops.setDescription("The number of packets failing the URPF check for a VRF on the interface and dropped by the managed device. Discontinuities in the value of this variable can occur at re-initialization of the management system, and at other times as indicated by the values of cipUrpfVrfIfDiscontinuityTime.")
_CipUrpfVrfIfDiscontinuityTime_Type = TimeStamp
_CipUrpfVrfIfDiscontinuityTime_Object = MibTableColumn
cipUrpfVrfIfDiscontinuityTime = _CipUrpfVrfIfDiscontinuityTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 2, 3, 1, 3),
    _CipUrpfVrfIfDiscontinuityTime_Type()
)
cipUrpfVrfIfDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfVrfIfDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfIfDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which the URPF counters for this VRF on this interface suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a value of zero.")
_CipUrpfInterfaceConfig_ObjectIdentity = ObjectIdentity
cipUrpfInterfaceConfig = _CipUrpfInterfaceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3)
)
_CipUrpfIfConfTable_Object = MibTable
cipUrpfIfConfTable = _CipUrpfIfConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cipUrpfIfConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfConfTable.setDescription("This table contains statistics information on URPF on an interface.")
_CipUrpfIfConfEntry_Object = MibTableRow
cipUrpfIfConfEntry = _CipUrpfIfConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    cipUrpfIfConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfConfEntry.setDescription("A row exists in this table if a row exists in cipUrpfIfMonTable.")


class _CipUrpfIfDropRateNotifyEnable_Type(TruthValue):
    """Custom type cipUrpfIfDropRateNotifyEnable based on TruthValue"""
    defaultValue = 2


_CipUrpfIfDropRateNotifyEnable_Type.__name__ = "TruthValue"
_CipUrpfIfDropRateNotifyEnable_Object = MibTableColumn
cipUrpfIfDropRateNotifyEnable = _CipUrpfIfDropRateNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1, 1),
    _CipUrpfIfDropRateNotifyEnable_Type()
)
cipUrpfIfDropRateNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipUrpfIfDropRateNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfDropRateNotifyEnable.setDescription("This object specifies whether the system produces the cipUrpfIfDropRateNotify notification as a result of URPF dropping of version cipUrpfIfIpVersion IP packets on this interface. A false value prevents such notifications from being generated by this system.")


class _CipUrpfIfNotifyDropRateThreshold_Type(Unsigned32):
    """Custom type cipUrpfIfNotifyDropRateThreshold based on Unsigned32"""
    defaultValue = 1000


_CipUrpfIfNotifyDropRateThreshold_Type.__name__ = "Unsigned32"
_CipUrpfIfNotifyDropRateThreshold_Object = MibTableColumn
cipUrpfIfNotifyDropRateThreshold = _CipUrpfIfNotifyDropRateThreshold_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1, 2),
    _CipUrpfIfNotifyDropRateThreshold_Type()
)
cipUrpfIfNotifyDropRateThreshold.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipUrpfIfNotifyDropRateThreshold.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfNotifyDropRateThreshold.setUnits("packets/second")
if mibBuilder.loadTexts:
    cipUrpfIfNotifyDropRateThreshold.setDescription("When the calculated rate of URPF packet drops (cipUrpfIfDropRate) meets or exceeds the value specified by this object, a cipUrpfIfDropRateNotify notification is sent if cipUrpfIfDropRateNotifyEnable is set to true, and no such notification for the IP version has been sent for this interface for the hold-down period. Note that due to the calculation used for drop rate, if there are less than n drop events in an n-second period the notification will not be generated. To allow for the detection of a small number of drop events, the value 0 (zero) is used to indicate that if any drop events occur during the interval, a notification is generated.")


class _CipUrpfIfNotifyDrHoldDownReset_Type(TruthValue):
    """Custom type cipUrpfIfNotifyDrHoldDownReset based on TruthValue"""
    defaultValue = 2


_CipUrpfIfNotifyDrHoldDownReset_Type.__name__ = "TruthValue"
_CipUrpfIfNotifyDrHoldDownReset_Object = MibTableColumn
cipUrpfIfNotifyDrHoldDownReset = _CipUrpfIfNotifyDrHoldDownReset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1, 3),
    _CipUrpfIfNotifyDrHoldDownReset_Type()
)
cipUrpfIfNotifyDrHoldDownReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipUrpfIfNotifyDrHoldDownReset.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfNotifyDrHoldDownReset.setDescription("Setting this object to true causes the five-minute hold-down timer for emitting URPF drop rate notifications for IP version cipUrpfIfIpVersion on the interface to be short-circuited. If a notification is due and would be emitted for the interface if the five-minutes elapsed, setting this object will cause the notification to be sent. This is a trigger, and doesn't hold information. It is set and an action is performed. Therefore a get for this object always returns false.")


class _CipUrpfIfCheckStrict_Type(Integer32):
    """Custom type cipUrpfIfCheckStrict based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("strict", 1),
          ("loose", 2))
    )


_CipUrpfIfCheckStrict_Type.__name__ = "Integer32"
_CipUrpfIfCheckStrict_Object = MibTableColumn
cipUrpfIfCheckStrict = _CipUrpfIfCheckStrict_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1, 4),
    _CipUrpfIfCheckStrict_Type()
)
cipUrpfIfCheckStrict.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfCheckStrict.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfCheckStrict.setDescription("Interface configuration indicating the strictness of the reachability check performed on the interface. - strict: check that source addr is reachable via the interface it came in on. - loose : check that source addr is reachable via some interface on the device.")


class _CipUrpfIfWhichRouteTableID_Type(Integer32):
    """Custom type cipUrpfIfWhichRouteTableID based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("default", 1),
          ("vrf", 2))
    )


_CipUrpfIfWhichRouteTableID_Type.__name__ = "Integer32"
_CipUrpfIfWhichRouteTableID_Object = MibTableColumn
cipUrpfIfWhichRouteTableID = _CipUrpfIfWhichRouteTableID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1, 5),
    _CipUrpfIfWhichRouteTableID_Type()
)
cipUrpfIfWhichRouteTableID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfWhichRouteTableID.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfWhichRouteTableID.setDescription("Interface configuration indicating the routing table consulted for the reachability check: - default: the non-private routing table for of the managed system. - vrf : a particular VPN routing table.")


class _CipUrpfIfVrfName_Type(SnmpAdminString):
    """Custom type cipUrpfIfVrfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CipUrpfIfVrfName_Type.__name__ = "SnmpAdminString"
_CipUrpfIfVrfName_Object = MibTableColumn
cipUrpfIfVrfName = _CipUrpfIfVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 3, 1, 1, 6),
    _CipUrpfIfVrfName_Type()
)
cipUrpfIfVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfIfVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfIfVrfName.setDescription("If the value of cipUrpfIfWhichRouteTableID is 'vrf', the name of the VRF Table. Otherwise a zero-length string.")
_CipUrpfVrf_ObjectIdentity = ObjectIdentity
cipUrpfVrf = _CipUrpfVrf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 4)
)
_CipUrpfVrfTable_Object = MibTable
cipUrpfVrfTable = _CipUrpfVrfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cipUrpfVrfTable.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfTable.setDescription("This table enables indexing URPF drop statistics by Virtual Routing and Forwarding instances.")
_CipUrpfVrfEntry_Object = MibTableRow
cipUrpfVrfEntry = _CipUrpfVrfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 4, 1, 1)
)
cipUrpfVrfEntry.setIndexNames(
    (0, "CISCO-IP-URPF-MIB", "cipUrpfVrfName"),
)
if mibBuilder.loadTexts:
    cipUrpfVrfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfEntry.setDescription("An entry exists for a VRF if and only if the VRF is associated with an interface that is configured to perform IP URPF checking using the routing table for that VRF.")


class _CipUrpfVrfName_Type(SnmpAdminString):
    """Custom type cipUrpfVrfName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CipUrpfVrfName_Type.__name__ = "SnmpAdminString"
_CipUrpfVrfName_Object = MibTableColumn
cipUrpfVrfName = _CipUrpfVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 1, 4, 1, 1, 1),
    _CipUrpfVrfName_Type()
)
cipUrpfVrfName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipUrpfVrfName.setStatus("current")
if mibBuilder.loadTexts:
    cipUrpfVrfName.setDescription("This field is used to specify the VRF Table name.")
_CiscoIpUrpfMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIpUrpfMIBConformance = _CiscoIpUrpfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2)
)
_CiscoIpUrpfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpUrpfMIBCompliances = _CiscoIpUrpfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2, 1)
)
_CiscoIpUrpfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpUrpfMIBGroups = _CiscoIpUrpfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2, 2)
)
cipUrpfIfMonEntry.registerAugmentions(
    ("CISCO-IP-URPF-MIB",
     "cipUrpfIfConfEntry")
)
cipUrpfIfConfEntry.setIndexNames(*cipUrpfIfMonEntry.getIndexNames())

# Managed Objects groups

ciscoIpUrpfMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2, 2, 1)
)
ciscoIpUrpfMIBMainObjectGroup.setObjects(
      *(("CISCO-IP-URPF-MIB", "cipUrpfDropRateWindow"),
        ("CISCO-IP-URPF-MIB", "cipUrpfComputeInterval"),
        ("CISCO-IP-URPF-MIB", "cipUrpfDropNotifyHoldDownTime"),
        ("CISCO-IP-URPF-MIB", "cipUrpfDrops"),
        ("CISCO-IP-URPF-MIB", "cipUrpfDropRate"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfDrops"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfSuppressedDrops"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfDropRate"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfDropRateNotifyEnable"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfNotifyDropRateThreshold"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfNotifyDrHoldDownReset"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfCheckStrict"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBMainObjectGroup.setDescription("The collection of common counter objects, those needed by other objects, and the common interface table.")

ciscoIpUrpfMIBVrfObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2, 2, 2)
)
ciscoIpUrpfMIBVrfObjectGroup.setObjects(
      *(("CISCO-IP-URPF-MIB", "cipUrpfVrfName"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfWhichRouteTableID"),
        ("CISCO-IP-URPF-MIB", "cipUrpfIfVrfName"),
        ("CISCO-IP-URPF-MIB", "cipUrpfVrfIfDrops"),
        ("CISCO-IP-URPF-MIB", "cipUrpfVrfIfDiscontinuityTime"))
)
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBVrfObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBVrfObjectGroup.setDescription("The collection of objects needed to index by VRF.")


# Notification objects

cipUrpfIfDropRateNotify = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 0, 1)
)
cipUrpfIfDropRateNotify.setObjects(
    ("CISCO-IP-URPF-MIB", "cipUrpfIfDropRate")
)
if mibBuilder.loadTexts:
    cipUrpfIfDropRateNotify.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipUrpfIfDropRateNotify.setDescription("This notification is generated when cipUrpfIfDropRateNotifyEnable is set to true and the calculated URPF drop rate (cipUrpfIfDropRate) exceeds the notification threshold drop rate (cipUrpfIfNotifyDropRateThreshold). Note the exceptional value of 0 for threshold allows notification generation if any drop events occur in an interval. After generating this notification, another such notification will not be sent out for a minimum of five minutes (note the exception to this provided by cipUrpfIfNotifyDrHoldDownReset). The object value present in the notification is the the drop rate that exceeded the threshold.")


# Notifications groups

ciscoIpUrpfMIBNotifyGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2, 2, 6)
)
ciscoIpUrpfMIBNotifyGroup.setObjects(
    ("CISCO-IP-URPF-MIB", "cipUrpfIfDropRateNotify")
)
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBNotifyGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBNotifyGroup.setDescription("The collection of objects which are used to specify notifications for URPF.")


# Agent capabilities


# Module compliance

ciscoIpUrpfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 451, 2, 1, 1)
)
ciscoIpUrpfMIBCompliance.setObjects(
      *(("CISCO-IP-URPF-MIB", "ciscoIpUrpfMIBMainObjectGroup"),
        ("CISCO-IP-URPF-MIB", "ciscoIpUrpfMIBNotifyGroup"),
        ("CISCO-IP-URPF-MIB", "ciscoIpUrpfMIBVrfObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpUrpfMIBCompliance.setDescription("An SNMP entity can implement this module to provide URPF problem diagnosis information.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-URPF-MIB",
    **{"UnicastRpfType": UnicastRpfType,
       "UnicastRpfOptions": UnicastRpfOptions,
       "ciscoIpUrpfMIB": ciscoIpUrpfMIB,
       "ciscoIpUrpfMIBNotifs": ciscoIpUrpfMIBNotifs,
       "cipUrpfIfDropRateNotify": cipUrpfIfDropRateNotify,
       "ciscoIpUrpfMIBObjects": ciscoIpUrpfMIBObjects,
       "cipUrpfScalar": cipUrpfScalar,
       "cipUrpfDropRateWindow": cipUrpfDropRateWindow,
       "cipUrpfComputeInterval": cipUrpfComputeInterval,
       "cipUrpfDropNotifyHoldDownTime": cipUrpfDropNotifyHoldDownTime,
       "cipUrpfStatistics": cipUrpfStatistics,
       "cipUrpfTable": cipUrpfTable,
       "cipUrpfEntry": cipUrpfEntry,
       "cipUrpfIpVersion": cipUrpfIpVersion,
       "cipUrpfDrops": cipUrpfDrops,
       "cipUrpfDropRate": cipUrpfDropRate,
       "cipUrpfIfMonTable": cipUrpfIfMonTable,
       "cipUrpfIfMonEntry": cipUrpfIfMonEntry,
       "cipUrpfIfIpVersion": cipUrpfIfIpVersion,
       "cipUrpfIfDrops": cipUrpfIfDrops,
       "cipUrpfIfSuppressedDrops": cipUrpfIfSuppressedDrops,
       "cipUrpfIfDropRate": cipUrpfIfDropRate,
       "cipUrpfIfDiscontinuityTime": cipUrpfIfDiscontinuityTime,
       "cipUrpfVrfIfTable": cipUrpfVrfIfTable,
       "cipUrpfVrfIfEntry": cipUrpfVrfIfEntry,
       "cipUrpfVrfIfDrops": cipUrpfVrfIfDrops,
       "cipUrpfVrfIfDiscontinuityTime": cipUrpfVrfIfDiscontinuityTime,
       "cipUrpfInterfaceConfig": cipUrpfInterfaceConfig,
       "cipUrpfIfConfTable": cipUrpfIfConfTable,
       "cipUrpfIfConfEntry": cipUrpfIfConfEntry,
       "cipUrpfIfDropRateNotifyEnable": cipUrpfIfDropRateNotifyEnable,
       "cipUrpfIfNotifyDropRateThreshold": cipUrpfIfNotifyDropRateThreshold,
       "cipUrpfIfNotifyDrHoldDownReset": cipUrpfIfNotifyDrHoldDownReset,
       "cipUrpfIfCheckStrict": cipUrpfIfCheckStrict,
       "cipUrpfIfWhichRouteTableID": cipUrpfIfWhichRouteTableID,
       "cipUrpfIfVrfName": cipUrpfIfVrfName,
       "cipUrpfVrf": cipUrpfVrf,
       "cipUrpfVrfTable": cipUrpfVrfTable,
       "cipUrpfVrfEntry": cipUrpfVrfEntry,
       "cipUrpfVrfName": cipUrpfVrfName,
       "ciscoIpUrpfMIBConformance": ciscoIpUrpfMIBConformance,
       "ciscoIpUrpfMIBCompliances": ciscoIpUrpfMIBCompliances,
       "ciscoIpUrpfMIBCompliance": ciscoIpUrpfMIBCompliance,
       "ciscoIpUrpfMIBGroups": ciscoIpUrpfMIBGroups,
       "ciscoIpUrpfMIBMainObjectGroup": ciscoIpUrpfMIBMainObjectGroup,
       "ciscoIpUrpfMIBVrfObjectGroup": ciscoIpUrpfMIBVrfObjectGroup,
       "ciscoIpUrpfMIBNotifyGroup": ciscoIpUrpfMIBNotifyGroup}
)
