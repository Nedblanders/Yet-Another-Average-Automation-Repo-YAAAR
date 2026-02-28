# SNMP MIB module (CISCO-BSC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-BSC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:07:23 2026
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
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoBscMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36)
)
if mibBuilder.loadTexts:
    ciscoBscMIB.setRevisions(
        ("2004-08-25 00:00",
         "1997-01-25 00:00",
         "1995-08-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoBscMIB.setLastUpdated("200408250000Z")
if mibBuilder.loadTexts:
    ciscoBscMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoBscMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-bisync@cisco.com")
if mibBuilder.loadTexts:
    ciscoBscMIB.setDescription("The MIB module for BSC. Overview of BSC MIB MIB description The BSC MIB provides the configuration and operational information on Cisco's Binary Synchronous Communications implementation. The following entities are managed: 1) BSC ports (serial interfaces) 2) BSC Control Units (stations on a port) The BSC ports are identified by the interface index, and additional information about this interface can be obtained from the Cisco Serial Interface MIB. The BSC Control Units are identified by the Control Unit address; this is the address used by BSTUN to route the BSC traffic - it is therefore equivalent to the bstunRouteStationAddress in the bstunRouteTable MIB. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_BscObjects_ObjectIdentity = ObjectIdentity
bscObjects = _BscObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1)
)
_BscPorts_ObjectIdentity = ObjectIdentity
bscPorts = _BscPorts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1)
)
_BscPortTable_Object = MibTable
bscPortTable = _BscPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1)
)
if mibBuilder.loadTexts:
    bscPortTable.setStatus("current")
if mibBuilder.loadTexts:
    bscPortTable.setDescription("A list of port (serial interfaces) which have been configured to support a BSC BSTUN group.")
_BscPortEntry_Object = MibTableRow
bscPortEntry = _BscPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1)
)
bscPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    bscPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    bscPortEntry.setDescription("Status and parameter values for a port.")


class _BscPortRole_Type(Integer32):
    """Custom type bscPortRole based on Integer32"""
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
        *(("primary", 1),
          ("secondary", 2),
          ("contention", 3),
          ("dialContention", 4),
          ("generic", 5))
    )


_BscPortRole_Type.__name__ = "Integer32"
_BscPortRole_Object = MibTableColumn
bscPortRole = _BscPortRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 1),
    _BscPortRole_Type()
)
bscPortRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortRole.setStatus("current")
if mibBuilder.loadTexts:
    bscPortRole.setDescription("The router's DLC role to the attached node. If the bscPortRole is primary, this implies that the port is connected to a remote secondary device. If the role is generic, this indicates that the port will be running framed bisynchronous frames with an unknown protocol. If this object does not have the value 'contention' then bscPortVirtualAddress will not be instantiated. If this object does not have the value 'dialContention' then bscPortContentionDialTimeout will not be instantiated.")


class _BscPortCodeSet_Type(Integer32):
    """Custom type bscPortCodeSet based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ebcdic", 1),
          ("ascii", 2))
    )


_BscPortCodeSet_Type.__name__ = "Integer32"
_BscPortCodeSet_Object = MibTableColumn
bscPortCodeSet = _BscPortCodeSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 2),
    _BscPortCodeSet_Type()
)
bscPortCodeSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortCodeSet.setStatus("current")
if mibBuilder.loadTexts:
    bscPortCodeSet.setDescription("The code set used for the line controls.")


class _BscPortPause_Type(Integer32):
    """Custom type bscPortPause based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_BscPortPause_Type.__name__ = "Integer32"
_BscPortPause_Object = MibTableColumn
bscPortPause = _BscPortPause_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 3),
    _BscPortPause_Type()
)
bscPortPause.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortPause.setStatus("current")
if mibBuilder.loadTexts:
    bscPortPause.setDescription("For primary, it is the minimum time to be taken for a cycle round the active poll table; if this time has not elapsed when the bottom of the poll table is reached, then polling will pause until this timer expires. A value of zero means there will be no pause between cycles round the poll table. For secondary, the pause time out is the delay taken before sending a response to a poll when it has no data frame to send. The units are tenths of a second. The default is 10 (1 second).")


class _BscPortServlim_Type(Integer32):
    """Custom type bscPortServlim based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_BscPortServlim_Type.__name__ = "Integer32"
_BscPortServlim_Object = MibTableColumn
bscPortServlim = _BscPortServlim_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 4),
    _BscPortServlim_Type()
)
bscPortServlim.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortServlim.setStatus("current")
if mibBuilder.loadTexts:
    bscPortServlim.setDescription("This parameter is valid for primary only. It is the number of times the active poll table will be cycled before a non-responding control unit will be polled. The default is 3.")


class _BscPortPollTimeout_Type(Integer32):
    """Custom type bscPortPollTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_BscPortPollTimeout_Type.__name__ = "Integer32"
_BscPortPollTimeout_Object = MibTableColumn
bscPortPollTimeout = _BscPortPollTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 5),
    _BscPortPollTimeout_Type()
)
bscPortPollTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortPollTimeout.setStatus("current")
if mibBuilder.loadTexts:
    bscPortPollTimeout.setDescription("This parameter is valid for primary only. It is the time that the primary will wait for a response to a poll or select. The units are tenths of a second. The default is 10 (1 second).")


class _BscPortRecoveryRetries_Type(Integer32):
    """Custom type bscPortRecoveryRetries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 100),
    )


_BscPortRecoveryRetries_Type.__name__ = "Integer32"
_BscPortRecoveryRetries_Object = MibTableColumn
bscPortRecoveryRetries = _BscPortRecoveryRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 6),
    _BscPortRecoveryRetries_Type()
)
bscPortRecoveryRetries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortRecoveryRetries.setStatus("current")
if mibBuilder.loadTexts:
    bscPortRecoveryRetries.setDescription("This is the number of times that a recovery sequence will be retried before the connection is considered to have failed. The default is 5.")
_BscPortUnknownControlUnitsReceived_Type = Counter32
_BscPortUnknownControlUnitsReceived_Object = MibTableColumn
bscPortUnknownControlUnitsReceived = _BscPortUnknownControlUnitsReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 7),
    _BscPortUnknownControlUnitsReceived_Type()
)
bscPortUnknownControlUnitsReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortUnknownControlUnitsReceived.setStatus("current")
if mibBuilder.loadTexts:
    bscPortUnknownControlUnitsReceived.setDescription("Count of frames received from the serial interface with an unsupported control unit address. If this value is non-zero it indicates a problem in the configuration.")
_BscPortSoftErrors_Type = Counter32
_BscPortSoftErrors_Object = MibTableColumn
bscPortSoftErrors = _BscPortSoftErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 8),
    _BscPortSoftErrors_Type()
)
bscPortSoftErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortSoftErrors.setStatus("current")
if mibBuilder.loadTexts:
    bscPortSoftErrors.setDescription("Count of soft errors; these are errors which have been recovered. This includes CRC errors received, frames which were retransmitted for any reason (NAK received or the wrong ACK received), etc. This count is a measure of the quality of the port/line, but should be considered in relation to the amount of traffic on the port (frames or bytes sent and received). This count includes all control unit soft errors on this port, plus errors which were not for a specific control unit.")
_BscPortHardErrors_Type = Counter32
_BscPortHardErrors_Object = MibTableColumn
bscPortHardErrors = _BscPortHardErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 9),
    _BscPortHardErrors_Type()
)
bscPortHardErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortHardErrors.setStatus("current")
if mibBuilder.loadTexts:
    bscPortHardErrors.setDescription("Count of hard errors; these are errors which have not been recovered after bscPortRecoveryRetries number of retries, and therefore the connection has been terminated. These errors could be caused by a hardware error in the line or in the remote device; or possibly the bscPortRecoveryRetries value is set too low for the quality of the line. This count includes all control unit hard errors on this port, plus errors which were not for a specific control unit.")
_BscPortProtocolViolations_Type = Counter32
_BscPortProtocolViolations_Object = MibTableColumn
bscPortProtocolViolations = _BscPortProtocolViolations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 10),
    _BscPortProtocolViolations_Type()
)
bscPortProtocolViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortProtocolViolations.setStatus("current")
if mibBuilder.loadTexts:
    bscPortProtocolViolations.setDescription("Count of protocol violations. This counter is incremented when an unexpected BSC Data Link Control character is received from the remote device; that is, the control character is invalid in the current state of the local BSC FSM. This indicates that there is an incompatibility between the two implementations of the BSC protocol. This count includes all control unit protocol violations on this port, plus errors which were not for a specific control unit.")


class _BscPortHostTimeout_Type(Integer32):
    """Custom type bscPortHostTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 3000),
    )


_BscPortHostTimeout_Type.__name__ = "Integer32"
_BscPortHostTimeout_Object = MibTableColumn
bscPortHostTimeout = _BscPortHostTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 11),
    _BscPortHostTimeout_Type()
)
bscPortHostTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortHostTimeout.setStatus("current")
if mibBuilder.loadTexts:
    bscPortHostTimeout.setUnits("deciseconds")
if mibBuilder.loadTexts:
    bscPortHostTimeout.setDescription("This parameter is valid for interfaces configured secondary which additionally are running local-acknowledgement. If the configuration does not match the value will be shown as zero. It is the time the interface will wait for a poll from the host before putting the CU on the inactive list. The default is 60 seconds.")
_BscPortSpecPoll_Type = TruthValue
_BscPortSpecPoll_Object = MibTableColumn
bscPortSpecPoll = _BscPortSpecPoll_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 12),
    _BscPortSpecPoll_Type()
)
bscPortSpecPoll.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortSpecPoll.setStatus("current")
if mibBuilder.loadTexts:
    bscPortSpecPoll.setDescription("This parameter is valid for primary, local-acknowledgement interfaces only. It is set to TRUE when the interface is configured to treat specific polls as general polls. If the configuration cannot support this value, it will be set to FALSE. The default is FALSE.")


class _BscPortVirtualAddress_Type(Integer32):
    """Custom type bscPortVirtualAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 254),
    )


_BscPortVirtualAddress_Type.__name__ = "Integer32"
_BscPortVirtualAddress_Object = MibTableColumn
bscPortVirtualAddress = _BscPortVirtualAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 13),
    _BscPortVirtualAddress_Type()
)
bscPortVirtualAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortVirtualAddress.setStatus("current")
if mibBuilder.loadTexts:
    bscPortVirtualAddress.setDescription("This parameter is valid for contention only. It is the address to be used for this interface when the remote peer router is being used as a concentrator. The default is 01.")


class _BscPortContentionDialTimeout_Type(Integer32):
    """Custom type bscPortContentionDialTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2, 30),
    )


_BscPortContentionDialTimeout_Type.__name__ = "Integer32"
_BscPortContentionDialTimeout_Object = MibTableColumn
bscPortContentionDialTimeout = _BscPortContentionDialTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 1, 1, 1, 14),
    _BscPortContentionDialTimeout_Type()
)
bscPortContentionDialTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscPortContentionDialTimeout.setStatus("current")
if mibBuilder.loadTexts:
    bscPortContentionDialTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    bscPortContentionDialTimeout.setDescription("This parameter is valid for dialContention only. It is the amount of time an interface can be quiescent before return the interface to the dial-in pool. The default is 5 seconds.")
_BscControlUnits_ObjectIdentity = ObjectIdentity
bscControlUnits = _BscControlUnits_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2)
)
_BscControlUnitTable_Object = MibTable
bscControlUnitTable = _BscControlUnitTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1)
)
if mibBuilder.loadTexts:
    bscControlUnitTable.setStatus("current")
if mibBuilder.loadTexts:
    bscControlUnitTable.setDescription("A table containing information about specific Control Units.")
_BscCUEntry_Object = MibTableRow
bscCUEntry = _BscCUEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1)
)
bscCUEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-BSC-MIB", "bscCUAddress"),
)
if mibBuilder.loadTexts:
    bscCUEntry.setStatus("current")
if mibBuilder.loadTexts:
    bscCUEntry.setDescription("The information regarding a single Control Unit.")


class _BscCUAddress_Type(Integer32):
    """Custom type bscCUAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BscCUAddress_Type.__name__ = "Integer32"
_BscCUAddress_Object = MibTableColumn
bscCUAddress = _BscCUAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 1),
    _BscCUAddress_Type()
)
bscCUAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    bscCUAddress.setStatus("current")
if mibBuilder.loadTexts:
    bscCUAddress.setDescription("This value is the poll address of the BSC Control Unit. This address must be unique within a BSTUN Group.")


class _BscCUState_Type(Integer32):
    """Custom type bscCUState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2))
    )


_BscCUState_Type.__name__ = "Integer32"
_BscCUState_Object = MibTableColumn
bscCUState = _BscCUState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 2),
    _BscCUState_Type()
)
bscCUState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUState.setStatus("current")
if mibBuilder.loadTexts:
    bscCUState.setDescription("State of the BSC Control Unit; when active this indicates that the remote Control Unit is polling or responding to polls.")
_BscCUBytesSent_Type = Counter32
_BscCUBytesSent_Object = MibTableColumn
bscCUBytesSent = _BscCUBytesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 3),
    _BscCUBytesSent_Type()
)
bscCUBytesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUBytesSent.setStatus("current")
if mibBuilder.loadTexts:
    bscCUBytesSent.setDescription("Count of sent bytes (octets). Includes all control characters.")
_BscCUBytesReceived_Type = Counter32
_BscCUBytesReceived_Object = MibTableColumn
bscCUBytesReceived = _BscCUBytesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 4),
    _BscCUBytesReceived_Type()
)
bscCUBytesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUBytesReceived.setStatus("current")
if mibBuilder.loadTexts:
    bscCUBytesReceived.setDescription("Count of received bytes (octets). Includes all control characters.")
_BscCUTotalFramesSent_Type = Counter32
_BscCUTotalFramesSent_Object = MibTableColumn
bscCUTotalFramesSent = _BscCUTotalFramesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 5),
    _BscCUTotalFramesSent_Type()
)
bscCUTotalFramesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUTotalFramesSent.setStatus("current")
if mibBuilder.loadTexts:
    bscCUTotalFramesSent.setDescription("Count of sent frames (blocks). Includes all control frames.")
_BscCUTotalFramesReceived_Type = Counter32
_BscCUTotalFramesReceived_Object = MibTableColumn
bscCUTotalFramesReceived = _BscCUTotalFramesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 6),
    _BscCUTotalFramesReceived_Type()
)
bscCUTotalFramesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUTotalFramesReceived.setStatus("current")
if mibBuilder.loadTexts:
    bscCUTotalFramesReceived.setDescription("Count of received frames (blocks). Includes all control frames.")
_BscCUDataFramesSent_Type = Counter32
_BscCUDataFramesSent_Object = MibTableColumn
bscCUDataFramesSent = _BscCUDataFramesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 7),
    _BscCUDataFramesSent_Type()
)
bscCUDataFramesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUDataFramesSent.setStatus("current")
if mibBuilder.loadTexts:
    bscCUDataFramesSent.setDescription("Count of sent data frames (blocks).")
_BscCUDataFramesReceived_Type = Counter32
_BscCUDataFramesReceived_Object = MibTableColumn
bscCUDataFramesReceived = _BscCUDataFramesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 8),
    _BscCUDataFramesReceived_Type()
)
bscCUDataFramesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUDataFramesReceived.setStatus("current")
if mibBuilder.loadTexts:
    bscCUDataFramesReceived.setDescription("Count of received data frames (blocks).")
_BscCUSoftErrors_Type = Counter32
_BscCUSoftErrors_Object = MibTableColumn
bscCUSoftErrors = _BscCUSoftErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 9),
    _BscCUSoftErrors_Type()
)
bscCUSoftErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUSoftErrors.setStatus("current")
if mibBuilder.loadTexts:
    bscCUSoftErrors.setDescription("Count of soft errors; these are errors which have been recovered. This includes CRC errors received, frames which were retransmitted for any reason (NAK received or the wrong ACK received), etc. This count is a measure of the quality of the connection, but should be considered in relation to the amount of traffic on the connection (frames or bytes sent and received).")
_BscCUHardErrors_Type = Counter32
_BscCUHardErrors_Object = MibTableColumn
bscCUHardErrors = _BscCUHardErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 10),
    _BscCUHardErrors_Type()
)
bscCUHardErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUHardErrors.setStatus("current")
if mibBuilder.loadTexts:
    bscCUHardErrors.setDescription("Count of hard errors; these are errors which have not been recovered after bscPortRecoveryRetries number of retries, and therefore the connection has been terminated. These errors could be caused by a hardware error in the link or in the remote device; or possibly the bscPortRecoveryRetries value is set too low for the quality of the connection.")
_BscCUProtocolViolations_Type = Counter32
_BscCUProtocolViolations_Object = MibTableColumn
bscCUProtocolViolations = _BscCUProtocolViolations_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 2, 1, 1, 11),
    _BscCUProtocolViolations_Type()
)
bscCUProtocolViolations.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscCUProtocolViolations.setStatus("current")
if mibBuilder.loadTexts:
    bscCUProtocolViolations.setDescription("Count of protocol violations. This counter is incremented when an unexpected BSC Data Link Control character is received from the remote device; that is, the control character is invalid in the current state of the local BSC FSM. This indicates that there is an incompatibility between the two implementations of the BSC protocol.")
_BscExtAddresses_ObjectIdentity = ObjectIdentity
bscExtAddresses = _BscExtAddresses_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 3)
)
_BscExtAddressTable_Object = MibTable
bscExtAddressTable = _BscExtAddressTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 3, 1)
)
if mibBuilder.loadTexts:
    bscExtAddressTable.setStatus("current")
if mibBuilder.loadTexts:
    bscExtAddressTable.setDescription("List of all addresses configured by the bsc extended-address command. This applies only to interfaces with an ifType of 'bsc'. The address entries must be unique per interface.")
_BscExtAddressEntry_Object = MibTableRow
bscExtAddressEntry = _BscExtAddressEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 3, 1, 1)
)
bscExtAddressEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-BSC-MIB", "bscExtPollAddress"),
)
if mibBuilder.loadTexts:
    bscExtAddressEntry.setStatus("current")
if mibBuilder.loadTexts:
    bscExtAddressEntry.setDescription("The information regarding a single extended addresses.")


class _BscExtPollAddress_Type(Integer32):
    """Custom type bscExtPollAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BscExtPollAddress_Type.__name__ = "Integer32"
_BscExtPollAddress_Object = MibTableColumn
bscExtPollAddress = _BscExtPollAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 3, 1, 1, 1),
    _BscExtPollAddress_Type()
)
bscExtPollAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    bscExtPollAddress.setStatus("current")
if mibBuilder.loadTexts:
    bscExtPollAddress.setDescription("The poll address of the station configured by the bsc extended-address command.")


class _BscExtSelectAddress_Type(Integer32):
    """Custom type bscExtSelectAddress based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )


_BscExtSelectAddress_Type.__name__ = "Integer32"
_BscExtSelectAddress_Object = MibTableColumn
bscExtSelectAddress = _BscExtSelectAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 1, 3, 1, 1, 2),
    _BscExtSelectAddress_Type()
)
bscExtSelectAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    bscExtSelectAddress.setStatus("current")
if mibBuilder.loadTexts:
    bscExtSelectAddress.setDescription("The select address of the station configured by the bsc extended-address command.")
_BscMibConformance_ObjectIdentity = ObjectIdentity
bscMibConformance = _BscMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3)
)
_BscMibCompliances_ObjectIdentity = ObjectIdentity
bscMibCompliances = _BscMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 1)
)
_BscMibGroups_ObjectIdentity = ObjectIdentity
bscMibGroups = _BscMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 2)
)

# Managed Objects groups

bscPortsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 2, 1)
)
bscPortsGroup.setObjects(
      *(("CISCO-BSC-MIB", "bscPortRole"),
        ("CISCO-BSC-MIB", "bscPortCodeSet"),
        ("CISCO-BSC-MIB", "bscPortPause"),
        ("CISCO-BSC-MIB", "bscPortServlim"),
        ("CISCO-BSC-MIB", "bscPortPollTimeout"),
        ("CISCO-BSC-MIB", "bscPortRecoveryRetries"),
        ("CISCO-BSC-MIB", "bscPortUnknownControlUnitsReceived"),
        ("CISCO-BSC-MIB", "bscPortSoftErrors"),
        ("CISCO-BSC-MIB", "bscPortHardErrors"),
        ("CISCO-BSC-MIB", "bscPortProtocolViolations"))
)
if mibBuilder.loadTexts:
    bscPortsGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    bscPortsGroup.setDescription("A collection of objects providing information about BSC enabled interfaces.")

bscControlUnitsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 2, 2)
)
bscControlUnitsGroup.setObjects(
      *(("CISCO-BSC-MIB", "bscCUState"),
        ("CISCO-BSC-MIB", "bscCUBytesSent"),
        ("CISCO-BSC-MIB", "bscCUBytesReceived"),
        ("CISCO-BSC-MIB", "bscCUTotalFramesSent"),
        ("CISCO-BSC-MIB", "bscCUTotalFramesReceived"),
        ("CISCO-BSC-MIB", "bscCUDataFramesSent"),
        ("CISCO-BSC-MIB", "bscCUDataFramesReceived"),
        ("CISCO-BSC-MIB", "bscCUSoftErrors"),
        ("CISCO-BSC-MIB", "bscCUHardErrors"),
        ("CISCO-BSC-MIB", "bscCUProtocolViolations"))
)
if mibBuilder.loadTexts:
    bscControlUnitsGroup.setStatus("current")
if mibBuilder.loadTexts:
    bscControlUnitsGroup.setDescription("A collection of objects providing information about BSC Control Units .")

bscPortsGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 2, 3)
)
bscPortsGroupRev1.setObjects(
      *(("CISCO-BSC-MIB", "bscPortRole"),
        ("CISCO-BSC-MIB", "bscPortCodeSet"),
        ("CISCO-BSC-MIB", "bscPortPause"),
        ("CISCO-BSC-MIB", "bscPortServlim"),
        ("CISCO-BSC-MIB", "bscPortPollTimeout"),
        ("CISCO-BSC-MIB", "bscPortRecoveryRetries"),
        ("CISCO-BSC-MIB", "bscPortUnknownControlUnitsReceived"),
        ("CISCO-BSC-MIB", "bscPortSoftErrors"),
        ("CISCO-BSC-MIB", "bscPortHardErrors"),
        ("CISCO-BSC-MIB", "bscPortProtocolViolations"),
        ("CISCO-BSC-MIB", "bscPortHostTimeout"),
        ("CISCO-BSC-MIB", "bscPortSpecPoll"),
        ("CISCO-BSC-MIB", "bscPortVirtualAddress"),
        ("CISCO-BSC-MIB", "bscPortContentionDialTimeout"))
)
if mibBuilder.loadTexts:
    bscPortsGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    bscPortsGroupRev1.setDescription("A collection of objects providing information about BSC enabled interfaces.")

bscExtAddressGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 2, 4)
)
bscExtAddressGroup.setObjects(
    ("CISCO-BSC-MIB", "bscExtSelectAddress")
)
if mibBuilder.loadTexts:
    bscExtAddressGroup.setStatus("current")
if mibBuilder.loadTexts:
    bscExtAddressGroup.setDescription("A collection of objects providing information about BSC extended addresses.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

bscMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 1, 1)
)
bscMibCompliance.setObjects(
      *(("CISCO-BSC-MIB", "bscPortsGroup"),
        ("CISCO-BSC-MIB", "bscControlUnitsGroup"))
)
if mibBuilder.loadTexts:
    bscMibCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    bscMibCompliance.setDescription("The compliance statement for BSTUN.")

bscMibComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 36, 3, 1, 2)
)
bscMibComplianceRev1.setObjects(
      *(("CISCO-BSC-MIB", "bscPortsGroupRev1"),
        ("CISCO-BSC-MIB", "bscControlUnitsGroup"),
        ("CISCO-BSC-MIB", "bscExtAddressGroup"))
)
if mibBuilder.loadTexts:
    bscMibComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    bscMibComplianceRev1.setDescription("The compliance statement for all Cisco Systems that implement BSC functions.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-BSC-MIB",
    **{"ciscoBscMIB": ciscoBscMIB,
       "bscObjects": bscObjects,
       "bscPorts": bscPorts,
       "bscPortTable": bscPortTable,
       "bscPortEntry": bscPortEntry,
       "bscPortRole": bscPortRole,
       "bscPortCodeSet": bscPortCodeSet,
       "bscPortPause": bscPortPause,
       "bscPortServlim": bscPortServlim,
       "bscPortPollTimeout": bscPortPollTimeout,
       "bscPortRecoveryRetries": bscPortRecoveryRetries,
       "bscPortUnknownControlUnitsReceived": bscPortUnknownControlUnitsReceived,
       "bscPortSoftErrors": bscPortSoftErrors,
       "bscPortHardErrors": bscPortHardErrors,
       "bscPortProtocolViolations": bscPortProtocolViolations,
       "bscPortHostTimeout": bscPortHostTimeout,
       "bscPortSpecPoll": bscPortSpecPoll,
       "bscPortVirtualAddress": bscPortVirtualAddress,
       "bscPortContentionDialTimeout": bscPortContentionDialTimeout,
       "bscControlUnits": bscControlUnits,
       "bscControlUnitTable": bscControlUnitTable,
       "bscCUEntry": bscCUEntry,
       "bscCUAddress": bscCUAddress,
       "bscCUState": bscCUState,
       "bscCUBytesSent": bscCUBytesSent,
       "bscCUBytesReceived": bscCUBytesReceived,
       "bscCUTotalFramesSent": bscCUTotalFramesSent,
       "bscCUTotalFramesReceived": bscCUTotalFramesReceived,
       "bscCUDataFramesSent": bscCUDataFramesSent,
       "bscCUDataFramesReceived": bscCUDataFramesReceived,
       "bscCUSoftErrors": bscCUSoftErrors,
       "bscCUHardErrors": bscCUHardErrors,
       "bscCUProtocolViolations": bscCUProtocolViolations,
       "bscExtAddresses": bscExtAddresses,
       "bscExtAddressTable": bscExtAddressTable,
       "bscExtAddressEntry": bscExtAddressEntry,
       "bscExtPollAddress": bscExtPollAddress,
       "bscExtSelectAddress": bscExtSelectAddress,
       "bscMibConformance": bscMibConformance,
       "bscMibCompliances": bscMibCompliances,
       "bscMibCompliance": bscMibCompliance,
       "bscMibComplianceRev1": bscMibComplianceRev1,
       "bscMibGroups": bscMibGroups,
       "bscPortsGroup": bscPortsGroup,
       "bscControlUnitsGroup": bscControlUnitsGroup,
       "bscPortsGroupRev1": bscPortsGroupRev1,
       "bscExtAddressGroup": bscExtAddressGroup}
)
