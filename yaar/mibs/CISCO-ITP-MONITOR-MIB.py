# SNMP MIB module (CISCO-ITP-MONITOR-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-MONITOR-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:27 2026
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

(InetPortNumber,) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetPortNumber")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoItpmMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379)
)
if mibBuilder.loadTexts:
    ciscoItpmMIB.setRevisions(
        ("2004-07-20 00:00",
         "2003-10-31 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpmMIB.setLastUpdated("200407200000Z")
if mibBuilder.loadTexts:
    ciscoItpmMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpmMIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpmMIB.setDescription("The MIB for providing information related to monitoring SS7 links. This information can be used to manage the state of software used to collect all packets transported and received over a SS7 link. Abbreviations: MSU - Message Signalling Unit MTP - Message Transport Protocol SS7 - System No. 7 (SS7) Network")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoItpmMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoItpmMIBNotifs = _CiscoItpmMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 0)
)
_CiscoItpmMIBObjects_ObjectIdentity = ObjectIdentity
ciscoItpmMIBObjects = _CiscoItpmMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1)
)
_CItpmConn_ObjectIdentity = ObjectIdentity
cItpmConn = _CItpmConn_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1)
)
_CItpmConnTable_Object = MibTable
cItpmConnTable = _CItpmConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cItpmConnTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnTable.setDescription("This table provides information on connections used to collect information on SS7 links. Information in this table can be used to customize connection parameters. In addition, this table provides measurements and status information for each connection.")
_CItpmConnTableEntry_Object = MibTableRow
cItpmConnTableEntry = _CItpmConnTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1)
)
cItpmConnTableEntry.setIndexNames(
    (0, "CISCO-ITP-MONITOR-MIB", "cItpmConnPortNumber"),
)
if mibBuilder.loadTexts:
    cItpmConnTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnTableEntry.setDescription("An entry in the cItpmConnTable table.")
_CItpmConnPortNumber_Type = InetPortNumber
_CItpmConnPortNumber_Object = MibTableColumn
cItpmConnPortNumber = _CItpmConnPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 1),
    _CItpmConnPortNumber_Type()
)
cItpmConnPortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpmConnPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnPortNumber.setDescription("The port number used to establish TCP connection.")


class _CItpmConnKeepAlive_Type(Unsigned32):
    """Custom type cItpmConnKeepAlive based on Unsigned32"""
    defaultValue = 5000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 60000),
    )


_CItpmConnKeepAlive_Type.__name__ = "Unsigned32"
_CItpmConnKeepAlive_Object = MibTableColumn
cItpmConnKeepAlive = _CItpmConnKeepAlive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 2),
    _CItpmConnKeepAlive_Type()
)
cItpmConnKeepAlive.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmConnKeepAlive.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnKeepAlive.setUnits("milliseconds")
if mibBuilder.loadTexts:
    cItpmConnKeepAlive.setDescription("Specifies the keepalive time value in milliseconds. Keepalive packets are sent between the monitor and the remote server as a mechanism to ensure the TCP session is active and detect session failure in a timely manner. During periods of idle monitor traffic, the monitor will send a keepalive packet to the remote server at the specified interval. The monitor also expects to receive a keepalive packet from the remote server at the same interval. If the monitor does not receive a keepalive packet from the remote server in two times the keep alive value, the monitor will close the TCP session. The value of zero disables the keep alive processing.")


class _CItpmConnMaxQDepth_Type(Unsigned32):
    """Custom type cItpmConnMaxQDepth based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 100000),
    )


_CItpmConnMaxQDepth_Type.__name__ = "Unsigned32"
_CItpmConnMaxQDepth_Object = MibTableColumn
cItpmConnMaxQDepth = _CItpmConnMaxQDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 3),
    _CItpmConnMaxQDepth_Type()
)
cItpmConnMaxQDepth.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmConnMaxQDepth.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnMaxQDepth.setUnits("packets")
if mibBuilder.loadTexts:
    cItpmConnMaxQDepth.setDescription("The maximum number of packets that can be queued for transmission. If the monitor cannot send a TCP packet immediately, the packet will be queued for retransmit. This object defines the maximum number of TCP packets that may be queued for retransmit. Once the number of TCP packets on the queue reaches the value specified by this object, additional TCP packets will be dropped.")


class _CItpmConnCongOnset_Type(Unsigned32):
    """Custom type cItpmConnCongOnset based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 100000),
    )


_CItpmConnCongOnset_Type.__name__ = "Unsigned32"
_CItpmConnCongOnset_Object = MibTableColumn
cItpmConnCongOnset = _CItpmConnCongOnset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 4),
    _CItpmConnCongOnset_Type()
)
cItpmConnCongOnset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmConnCongOnset.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnCongOnset.setUnits("packets")
if mibBuilder.loadTexts:
    cItpmConnCongOnset.setDescription("Threshold used to mark onset of congestion. When the cItpmConnQueueDepth object reaches value specified by this object the connection will considered congested. It will remain congested until the cItpmConnQueueDepth object drops below the value specified by the cItpmConnCongAbate object.")


class _CItpmConnCongAbate_Type(Unsigned32):
    """Custom type cItpmConnCongAbate based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_CItpmConnCongAbate_Type.__name__ = "Unsigned32"
_CItpmConnCongAbate_Object = MibTableColumn
cItpmConnCongAbate = _CItpmConnCongAbate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 5),
    _CItpmConnCongAbate_Type()
)
cItpmConnCongAbate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmConnCongAbate.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnCongAbate.setUnits("packets")
if mibBuilder.loadTexts:
    cItpmConnCongAbate.setDescription("Threshold used to mark end of congestion. When the cItpmConnQueueDepth object drops below the value specified by this object the connection will exit congestion.")


class _CItpmConnRcvWindowSize_Type(Unsigned32):
    """Custom type cItpmConnRcvWindowSize based on Unsigned32"""
    defaultValue = 200000

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 1000000),
    )


_CItpmConnRcvWindowSize_Type.__name__ = "Unsigned32"
_CItpmConnRcvWindowSize_Object = MibTableColumn
cItpmConnRcvWindowSize = _CItpmConnRcvWindowSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 6),
    _CItpmConnRcvWindowSize_Type()
)
cItpmConnRcvWindowSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmConnRcvWindowSize.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnRcvWindowSize.setUnits("bytes")
if mibBuilder.loadTexts:
    cItpmConnRcvWindowSize.setDescription("The size of TCP receive window. This object defines the number of outstanding (unacknowledged) bytes that the ITP monitor can receive on TCP connection.")


class _CItpmConnFastStart_Type(TruthValue):
    """Custom type cItpmConnFastStart based on TruthValue"""
    defaultValue = 2


_CItpmConnFastStart_Type.__name__ = "TruthValue"
_CItpmConnFastStart_Object = MibTableColumn
cItpmConnFastStart = _CItpmConnFastStart_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 7),
    _CItpmConnFastStart_Type()
)
cItpmConnFastStart.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmConnFastStart.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnFastStart.setDescription("Defines the fast-start option for establishing TCP connectivity as follows. 'true' - FastStart is enabled. 'false' - FastStart is disabled. Normally, after the TCP session with the remote server is established, the monitor will not send MSUs from the monitored links to the server until the server responds to the first keepalive. This mechanism prevents the ITP from over-running the server until the TCP session and receive window sizes are fully established. Configuration of fast-start overrides this mechanism and allows the ITP to start sending MSUs to the server immediately after the TCP session is established. Caution should be used with the fast-start configuration as MSUs may be lost until the TCP session server and receive window sizes are fully established. ")


class _CItpmConnQueueDepth_Type(Gauge32):
    """Custom type cItpmConnQueueDepth based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100000),
    )


_CItpmConnQueueDepth_Type.__name__ = "Gauge32"
_CItpmConnQueueDepth_Object = MibTableColumn
cItpmConnQueueDepth = _CItpmConnQueueDepth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 8),
    _CItpmConnQueueDepth_Type()
)
cItpmConnQueueDepth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmConnQueueDepth.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnQueueDepth.setUnits("packets")
if mibBuilder.loadTexts:
    cItpmConnQueueDepth.setDescription("The number of packets queued for transmission. The maximum value is specified by the cItpmConnMaxQDepth object.")


class _CItpmConnMonitorState_Type(Integer32):
    """Custom type cItpmConnMonitorState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_CItpmConnMonitorState_Type.__name__ = "Integer32"
_CItpmConnMonitorState_Object = MibTableColumn
cItpmConnMonitorState = _CItpmConnMonitorState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 9),
    _CItpmConnMonitorState_Type()
)
cItpmConnMonitorState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmConnMonitorState.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnMonitorState.setDescription("The state of the connection as follows. 'active' - connection is transmitting SS7 link traffic to server. 'inactive' - connection is not transmitting SS7 link traffic to server.")
_CItpmConnCongestion_Type = TruthValue
_CItpmConnCongestion_Object = MibTableColumn
cItpmConnCongestion = _CItpmConnCongestion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 10),
    _CItpmConnCongestion_Type()
)
cItpmConnCongestion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmConnCongestion.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnCongestion.setDescription("Congestion indicator for connection as follows. 'true' - connection is congested. 'false' - connection not congested. Congestion onset occurs when the cItpmConnQueueDepth object reaches the maximum allowed value specified by the cItpmConnMaxQDepth object. Congestion abate occurs when the cItpmConnQueueDepth object reaches the maximum allowed value specified by the cItpmConnMaxQDepth object. ")
_CItpmConnCongCounts_Type = Counter32
_CItpmConnCongCounts_Object = MibTableColumn
cItpmConnCongCounts = _CItpmConnCongCounts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 1, 1, 11),
    _CItpmConnCongCounts_Type()
)
cItpmConnCongCounts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmConnCongCounts.setStatus("current")
if mibBuilder.loadTexts:
    cItpmConnCongCounts.setUnits("occurences")
if mibBuilder.loadTexts:
    cItpmConnCongCounts.setDescription("The number of times the connection has entered congestion.")
_CItpmLinkTable_Object = MibTable
cItpmLinkTable = _CItpmLinkTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cItpmLinkTable.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkTable.setDescription("This table provides information and measurements on the monitored SS7 links per connection. This table shares the cItpmConnPortNumber index with the cItpmConnTable.")
_CItpmLinkTableEntry_Object = MibTableRow
cItpmLinkTableEntry = _CItpmLinkTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1)
)
cItpmLinkTableEntry.setIndexNames(
    (0, "CISCO-ITP-MONITOR-MIB", "cItpmConnPortNumber"),
    (0, "CISCO-ITP-MONITOR-MIB", "cItpmLinkNumber"),
)
if mibBuilder.loadTexts:
    cItpmLinkTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkTableEntry.setDescription("An entry in the cItpmLinkTable table.")


class _CItpmLinkNumber_Type(Unsigned32):
    """Custom type cItpmLinkNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CItpmLinkNumber_Type.__name__ = "Unsigned32"
_CItpmLinkNumber_Object = MibTableColumn
cItpmLinkNumber = _CItpmLinkNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 1),
    _CItpmLinkNumber_Type()
)
cItpmLinkNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cItpmLinkNumber.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkNumber.setDescription("This object specifies the secondary index for objects in the cItpmLinkTable table. A unique number is assigned to each link when it is assigned to a connection.")


class _CItpmLinkDescription_Type(SnmpAdminString):
    """Custom type cItpmLinkDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CItpmLinkDescription_Type.__name__ = "SnmpAdminString"
_CItpmLinkDescription_Object = MibTableColumn
cItpmLinkDescription = _CItpmLinkDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 2),
    _CItpmLinkDescription_Type()
)
cItpmLinkDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkDescription.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkDescription.setDescription("Brief customer defined description.")


class _CItpmLinkSlotNumber_Type(Unsigned32):
    """Custom type cItpmLinkSlotNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 32767),
    )


_CItpmLinkSlotNumber_Type.__name__ = "Unsigned32"
_CItpmLinkSlotNumber_Object = MibTableColumn
cItpmLinkSlotNumber = _CItpmLinkSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 3),
    _CItpmLinkSlotNumber_Type()
)
cItpmLinkSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkSlotNumber.setDescription("The slot number support interface used to collect SS7 link traffic.")


class _CItpmLinkStatus_Type(Integer32):
    """Custom type cItpmLinkStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_CItpmLinkStatus_Type.__name__ = "Integer32"
_CItpmLinkStatus_Object = MibTableColumn
cItpmLinkStatus = _CItpmLinkStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 4),
    _CItpmLinkStatus_Type()
)
cItpmLinkStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkStatus.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkStatus.setDescription("The state of the monitored SS7 Link as follows. 'active' - SS7 link is available for monitoring. 'inactive' - SS7 link is unavailable for monitoring.")
_CItpmLinkRcvdMsus_Type = Counter32
_CItpmLinkRcvdMsus_Object = MibTableColumn
cItpmLinkRcvdMsus = _CItpmLinkRcvdMsus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 5),
    _CItpmLinkRcvdMsus_Type()
)
cItpmLinkRcvdMsus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsus.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsus.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsus.setDescription("The number of MSUs received on SS7 Link.")
_CItpmLinkRcvdMsuDrops_Type = Counter32
_CItpmLinkRcvdMsuDrops_Object = MibTableColumn
cItpmLinkRcvdMsuDrops = _CItpmLinkRcvdMsuDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 6),
    _CItpmLinkRcvdMsuDrops_Type()
)
cItpmLinkRcvdMsuDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsuDrops.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsuDrops.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsuDrops.setDescription("The number of MSUs that were received on SS7 Link and were dropped due to congestion.")
_CItpmLinkRcvdMsuRate_Type = Gauge32
_CItpmLinkRcvdMsuRate_Object = MibTableColumn
cItpmLinkRcvdMsuRate = _CItpmLinkRcvdMsuRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 7),
    _CItpmLinkRcvdMsuRate_Type()
)
cItpmLinkRcvdMsuRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsuRate.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsuRate.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cItpmLinkRcvdMsuRate.setDescription("The number of MSUs received on SS7 Link per second.")
_CItpmLinkRcvdBitsRate_Type = Gauge32
_CItpmLinkRcvdBitsRate_Object = MibTableColumn
cItpmLinkRcvdBitsRate = _CItpmLinkRcvdBitsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 8),
    _CItpmLinkRcvdBitsRate_Type()
)
cItpmLinkRcvdBitsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkRcvdBitsRate.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkRcvdBitsRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cItpmLinkRcvdBitsRate.setDescription("The number of bits received on SS7 Link per second.")
_CItpmLinkSentMsus_Type = Counter32
_CItpmLinkSentMsus_Object = MibTableColumn
cItpmLinkSentMsus = _CItpmLinkSentMsus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 9),
    _CItpmLinkSentMsus_Type()
)
cItpmLinkSentMsus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkSentMsus.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkSentMsus.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpmLinkSentMsus.setDescription("The number of MSUs sent on SS7 Link.")
_CItpmLinkSentMsuDrops_Type = Counter32
_CItpmLinkSentMsuDrops_Object = MibTableColumn
cItpmLinkSentMsuDrops = _CItpmLinkSentMsuDrops_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 10),
    _CItpmLinkSentMsuDrops_Type()
)
cItpmLinkSentMsuDrops.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkSentMsuDrops.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkSentMsuDrops.setUnits("MSUs")
if mibBuilder.loadTexts:
    cItpmLinkSentMsuDrops.setDescription("The number of MSUs that were sent on SS7 Link and were dropped due to congestion.")
_CItpmLinkSentMsuRate_Type = Gauge32
_CItpmLinkSentMsuRate_Object = MibTableColumn
cItpmLinkSentMsuRate = _CItpmLinkSentMsuRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 11),
    _CItpmLinkSentMsuRate_Type()
)
cItpmLinkSentMsuRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkSentMsuRate.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkSentMsuRate.setUnits("MSUs per second")
if mibBuilder.loadTexts:
    cItpmLinkSentMsuRate.setDescription("The number of MSUs sent on SS7 Link per second.")
_CItpmLinkSentBitsRate_Type = Gauge32
_CItpmLinkSentBitsRate_Object = MibTableColumn
cItpmLinkSentBitsRate = _CItpmLinkSentBitsRate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 1, 2, 1, 12),
    _CItpmLinkSentBitsRate_Type()
)
cItpmLinkSentBitsRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cItpmLinkSentBitsRate.setStatus("current")
if mibBuilder.loadTexts:
    cItpmLinkSentBitsRate.setUnits("bits per second")
if mibBuilder.loadTexts:
    cItpmLinkSentBitsRate.setDescription("The number of bits sent on SS7 Link per second.")
_CItpmLink_ObjectIdentity = ObjectIdentity
cItpmLink = _CItpmLink_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 2)
)


class _CItpmCongestionNotifEnabled_Type(TruthValue):
    """Custom type cItpmCongestionNotifEnabled based on TruthValue"""
    defaultValue = 2


_CItpmCongestionNotifEnabled_Type.__name__ = "TruthValue"
_CItpmCongestionNotifEnabled_Object = MibScalar
cItpmCongestionNotifEnabled = _CItpmCongestionNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 3),
    _CItpmCongestionNotifEnabled_Type()
)
cItpmCongestionNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmCongestionNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cItpmCongestionNotifEnabled.setDescription("The ITP monitor congestion States notification truth value. 'true' Indicates that cItpmCongestionNotifEnabled notification is to be generated when the state changes. That is, the notification generation is enabled. 'false' Indicates that cItpmCongestionNotifEnabled notification generation is disabled.")


class _CItpmMonitorStateNotifEnabled_Type(TruthValue):
    """Custom type cItpmMonitorStateNotifEnabled based on TruthValue"""
    defaultValue = 2


_CItpmMonitorStateNotifEnabled_Type.__name__ = "TruthValue"
_CItpmMonitorStateNotifEnabled_Object = MibScalar
cItpmMonitorStateNotifEnabled = _CItpmMonitorStateNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 1, 4),
    _CItpmMonitorStateNotifEnabled_Type()
)
cItpmMonitorStateNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cItpmMonitorStateNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cItpmMonitorStateNotifEnabled.setDescription("The ITP monitor state notification truth value. 'true' - Indicates that ciscoItpMonitorState notification is to be generated when the state of connection changes. That is, the notification generation is enabled. 'false' - Indicates that ciscoItpMonitorState notification generation is disabled.")
_CiscoItpmMIBConform_ObjectIdentity = ObjectIdentity
ciscoItpmMIBConform = _CiscoItpmMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2)
)
_CiscoItpmMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoItpmMIBCompliances = _CiscoItpmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 1)
)
_CiscoItpmMIBGroups_ObjectIdentity = ObjectIdentity
ciscoItpmMIBGroups = _CiscoItpmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 2)
)

# Managed Objects groups

ciscoItpmConnGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 2, 1)
)
ciscoItpmConnGroup.setObjects(
      *(("CISCO-ITP-MONITOR-MIB", "cItpmCongestionNotifEnabled"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnKeepAlive"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnMaxQDepth"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongOnset"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongAbate"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnRcvWindowSize"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnFastStart"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnQueueDepth"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnMonitorState"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongestion"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongCounts"))
)
if mibBuilder.loadTexts:
    ciscoItpmConnGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpmConnGroup.setDescription("ITP Monitor connection group.")

ciscoItpmLinkGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 2, 2)
)
ciscoItpmLinkGroup.setObjects(
      *(("CISCO-ITP-MONITOR-MIB", "cItpmLinkDescription"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkSlotNumber"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkStatus"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkRcvdMsus"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkRcvdMsuDrops"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkRcvdMsuRate"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkRcvdBitsRate"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkSentMsus"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkSentMsuDrops"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkSentMsuRate"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmLinkSentBitsRate"))
)
if mibBuilder.loadTexts:
    ciscoItpmLinkGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpmLinkGroup.setDescription("ITP Monitor SS7 Link group")

ciscoItpmConnGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 2, 4)
)
ciscoItpmConnGroupRev1.setObjects(
      *(("CISCO-ITP-MONITOR-MIB", "cItpmCongestionNotifEnabled"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmMonitorStateNotifEnabled"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnKeepAlive"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnMaxQDepth"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongOnset"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongAbate"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnRcvWindowSize"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnFastStart"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnQueueDepth"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnMonitorState"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongestion"),
        ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongCounts"))
)
if mibBuilder.loadTexts:
    ciscoItpmConnGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoItpmConnGroupRev1.setDescription("ITP Monitor connection group")


# Notification objects

ciscoItpMonitorCongestion = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 0, 1)
)
ciscoItpMonitorCongestion.setObjects(
    ("CISCO-ITP-MONITOR-MIB", "cItpmConnCongestion")
)
if mibBuilder.loadTexts:
    ciscoItpMonitorCongestion.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMonitorCongestion.setDescription("The notification generated when a connection enters or exits congestion state. The value of cItpmConnCongestion indicates new state.")

ciscoItpMonitorState = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 0, 2)
)
ciscoItpMonitorState.setObjects(
    ("CISCO-ITP-MONITOR-MIB", "cItpmConnMonitorState")
)
if mibBuilder.loadTexts:
    ciscoItpMonitorState.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpMonitorState.setDescription("The notification generated when a connection changes states. The value of cItpmConnMonitorState indicates new state.")


# Notifications groups

ciscoItpmNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 2, 3)
)
ciscoItpmNotificationsGroup.setObjects(
    ("CISCO-ITP-MONITOR-MIB", "ciscoItpMonitorCongestion")
)
if mibBuilder.loadTexts:
    ciscoItpmNotificationsGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpmNotificationsGroup.setDescription("ITP Monitor notification objects.")

ciscoItpmNotificationsGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 2, 5)
)
ciscoItpmNotificationsGroupRev1.setObjects(
      *(("CISCO-ITP-MONITOR-MIB", "ciscoItpMonitorCongestion"),
        ("CISCO-ITP-MONITOR-MIB", "ciscoItpMonitorState"))
)
if mibBuilder.loadTexts:
    ciscoItpmNotificationsGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpmNotificationsGroupRev1.setDescription("ITP Monitor notification objects.")


# Agent capabilities


# Module compliance

ciscoItpmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 1, 1)
)
ciscoItpmMIBCompliance.setObjects(
      *(("CISCO-ITP-MONITOR-MIB", "ciscoItpmConnGroup"),
        ("CISCO-ITP-MONITOR-MIB", "ciscoItpmLinkGroup"),
        ("CISCO-ITP-MONITOR-MIB", "ciscoItpmNotificationsGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpmMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpmMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ITP-MONITOR-MIB.my MIB")

ciscoItpmMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 379, 2, 1, 2)
)
ciscoItpmMIBComplianceRev1.setObjects(
      *(("CISCO-ITP-MONITOR-MIB", "ciscoItpmConnGroupRev1"),
        ("CISCO-ITP-MONITOR-MIB", "ciscoItpmLinkGroup"),
        ("CISCO-ITP-MONITOR-MIB", "ciscoItpmNotificationsGroupRev1"))
)
if mibBuilder.loadTexts:
    ciscoItpmMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoItpmMIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-ITP-MONITOR-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-MONITOR-MIB",
    **{"ciscoItpmMIB": ciscoItpmMIB,
       "ciscoItpmMIBNotifs": ciscoItpmMIBNotifs,
       "ciscoItpMonitorCongestion": ciscoItpMonitorCongestion,
       "ciscoItpMonitorState": ciscoItpMonitorState,
       "ciscoItpmMIBObjects": ciscoItpmMIBObjects,
       "cItpmConn": cItpmConn,
       "cItpmConnTable": cItpmConnTable,
       "cItpmConnTableEntry": cItpmConnTableEntry,
       "cItpmConnPortNumber": cItpmConnPortNumber,
       "cItpmConnKeepAlive": cItpmConnKeepAlive,
       "cItpmConnMaxQDepth": cItpmConnMaxQDepth,
       "cItpmConnCongOnset": cItpmConnCongOnset,
       "cItpmConnCongAbate": cItpmConnCongAbate,
       "cItpmConnRcvWindowSize": cItpmConnRcvWindowSize,
       "cItpmConnFastStart": cItpmConnFastStart,
       "cItpmConnQueueDepth": cItpmConnQueueDepth,
       "cItpmConnMonitorState": cItpmConnMonitorState,
       "cItpmConnCongestion": cItpmConnCongestion,
       "cItpmConnCongCounts": cItpmConnCongCounts,
       "cItpmLinkTable": cItpmLinkTable,
       "cItpmLinkTableEntry": cItpmLinkTableEntry,
       "cItpmLinkNumber": cItpmLinkNumber,
       "cItpmLinkDescription": cItpmLinkDescription,
       "cItpmLinkSlotNumber": cItpmLinkSlotNumber,
       "cItpmLinkStatus": cItpmLinkStatus,
       "cItpmLinkRcvdMsus": cItpmLinkRcvdMsus,
       "cItpmLinkRcvdMsuDrops": cItpmLinkRcvdMsuDrops,
       "cItpmLinkRcvdMsuRate": cItpmLinkRcvdMsuRate,
       "cItpmLinkRcvdBitsRate": cItpmLinkRcvdBitsRate,
       "cItpmLinkSentMsus": cItpmLinkSentMsus,
       "cItpmLinkSentMsuDrops": cItpmLinkSentMsuDrops,
       "cItpmLinkSentMsuRate": cItpmLinkSentMsuRate,
       "cItpmLinkSentBitsRate": cItpmLinkSentBitsRate,
       "cItpmLink": cItpmLink,
       "cItpmCongestionNotifEnabled": cItpmCongestionNotifEnabled,
       "cItpmMonitorStateNotifEnabled": cItpmMonitorStateNotifEnabled,
       "ciscoItpmMIBConform": ciscoItpmMIBConform,
       "ciscoItpmMIBCompliances": ciscoItpmMIBCompliances,
       "ciscoItpmMIBCompliance": ciscoItpmMIBCompliance,
       "ciscoItpmMIBComplianceRev1": ciscoItpmMIBComplianceRev1,
       "ciscoItpmMIBGroups": ciscoItpmMIBGroups,
       "ciscoItpmConnGroup": ciscoItpmConnGroup,
       "ciscoItpmLinkGroup": ciscoItpmLinkGroup,
       "ciscoItpmNotificationsGroup": ciscoItpmNotificationsGroup,
       "ciscoItpmConnGroupRev1": ciscoItpmConnGroupRev1,
       "ciscoItpmNotificationsGroupRev1": ciscoItpmNotificationsGroupRev1}
)
