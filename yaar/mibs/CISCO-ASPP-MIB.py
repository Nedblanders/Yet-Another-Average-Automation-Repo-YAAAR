# SNMP MIB module (CISCO-ASPP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ASPP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:48 2026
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

ciscoAsppMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 55)
)
if mibBuilder.loadTexts:
    ciscoAsppMIB.setRevisions(
        ("2003-02-10 00:00",
         "1995-08-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAsppMIB.setLastUpdated("200302100000Z")
if mibBuilder.loadTexts:
    ciscoAsppMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAsppMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-poll-async@cisco.com")
if mibBuilder.loadTexts:
    ciscoAsppMIB.setDescription("The ASPP MIB provides the configuration and operational information on asynchronous polled protocols such as the asynchronous security protocols that alarm monitoring companies use. The protocols are handled in passthrough mode. ASPP will handle the receiving and sending of the asychronous blocks. It will not perform any error checking. It is the responsibilty of the end-station to perform any required error recovery. A generic protocol has been created to support asychronous protocols. In some situations this doesn't work for all types since there is no alarm protocol standard. Specific vendor support has been included for the following vendor's alarm equipment and protocols: * adplex * adt - PollSelect - VariPoll * diebold * mdi * mosec (mosler) * gddb (Guang Dong Development Bank) - This protocol is similar to Burroughs Poll/Select The following example configuration shows how the ASPP MIB returns ASPP information, from either CISCO A or CISCO B. Security == ASP == Cisco == IP == Cisco == ASP == Alarm control A Network B Panel station The following entities are managed: 1) ASPP ports (serial interfaces) The ASPP ports are identified by the interface index, and additional information about this interface can be obtained from the Cisco Serial Interface MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AsppObjects_ObjectIdentity = ObjectIdentity
asppObjects = _AsppObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1)
)
_AsppPorts_ObjectIdentity = ObjectIdentity
asppPorts = _AsppPorts_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1)
)
_AsppPortTable_Object = MibTable
asppPortTable = _AsppPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1)
)
if mibBuilder.loadTexts:
    asppPortTable.setStatus("current")
if mibBuilder.loadTexts:
    asppPortTable.setDescription("A list of asynchronous interfaces which have been configured to support an asynchronous security protocol (ASP) BSTUN group.")
_AsppPortEntry_Object = MibTableRow
asppPortEntry = _AsppPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1)
)
asppPortEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    asppPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    asppPortEntry.setDescription("Current ASP configuration settings for an asynchronous port.")


class _AsppPortProtocol_Type(Integer32):
    """Custom type asppPortProtocol based on Integer32"""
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
              9)
        )
    )
    namedValues = NamedValues(
        *(("adplex", 1),
          ("adtPollSelect", 2),
          ("adtVariPoll", 3),
          ("diebold", 4),
          ("asyncGeneric", 5),
          ("mdi", 6),
          ("mosec", 7),
          ("gddb", 8),
          ("apos", 9))
    )


_AsppPortProtocol_Type.__name__ = "Integer32"
_AsppPortProtocol_Object = MibTableColumn
asppPortProtocol = _AsppPortProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 1),
    _AsppPortProtocol_Type()
)
asppPortProtocol.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortProtocol.setStatus("current")
if mibBuilder.loadTexts:
    asppPortProtocol.setDescription("Specifies type of asynchronous security protocol being used. These protocols are implemented by individual security alarm manufacturers. There is no standard protocol for alarm communications over RS-232 interfaces. asyncGeneric(5)- provides generic polled asynchronous support Specific vendor support has been included for the following vendor's alarm equipment and protocols: * adplex(1) * ADT - adtPollSelect(2) - adtVariPoll(3) * diebold(4) * mdi(6) * mosec(7) - mosler equipment * gddb(8) - Guang Dong Development Bank The protocol is similar to Burroughs Poll/Select. apos(9) - Protocol support for asynchronous POS devices for provide credit and debit card authorizations to an IP attached host.")


class _AsppPortRole_Type(Integer32):
    """Custom type asppPortRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("primary", 1),
          ("secondary", 2))
    )


_AsppPortRole_Type.__name__ = "Integer32"
_AsppPortRole_Object = MibTableColumn
asppPortRole = _AsppPortRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 2),
    _AsppPortRole_Type()
)
asppPortRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortRole.setStatus("current")
if mibBuilder.loadTexts:
    asppPortRole.setDescription("Specifies the router's protocol role. primary(1) - Indicates we are attaching to the terminal or alarm panel. secondary(2) - Indicates we are attaching to the host or alarm console..")


class _AsppPortReceiveInterFrameTimeout_Type(Integer32):
    """Custom type asppPortReceiveInterFrameTimeout based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1000),
    )


_AsppPortReceiveInterFrameTimeout_Type.__name__ = "Integer32"
_AsppPortReceiveInterFrameTimeout_Object = MibTableColumn
asppPortReceiveInterFrameTimeout = _AsppPortReceiveInterFrameTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 3),
    _AsppPortReceiveInterFrameTimeout_Type()
)
asppPortReceiveInterFrameTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortReceiveInterFrameTimeout.setStatus("current")
if mibBuilder.loadTexts:
    asppPortReceiveInterFrameTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    asppPortReceiveInterFrameTimeout.setDescription("Specifies the receive inter-frame-timeout period, used to delimit frames. Since all the protocols are implemented over RS-232 3-wire circuits (ie TX, RX and GND), the only general method for start-end frame detection is to monitor the time between received characters. If this time period exceeds the inter-frame timeout value, then frame end-start is detected.")


class _AsppPortDeviceAddressOffset_Type(Integer32):
    """Custom type asppPortDeviceAddressOffset based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_AsppPortDeviceAddressOffset_Type.__name__ = "Integer32"
_AsppPortDeviceAddressOffset_Object = MibTableColumn
asppPortDeviceAddressOffset = _AsppPortDeviceAddressOffset_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 4),
    _AsppPortDeviceAddressOffset_Type()
)
asppPortDeviceAddressOffset.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortDeviceAddressOffset.setStatus("current")
if mibBuilder.loadTexts:
    asppPortDeviceAddressOffset.setUnits("bytes")
if mibBuilder.loadTexts:
    asppPortDeviceAddressOffset.setReference("CISCO-BSTUN-MIB")
if mibBuilder.loadTexts:
    asppPortDeviceAddressOffset.setDescription("Specifies the byte offset within a frame, which contains the device address. This is used when the asynchronous interface is configured to use the async generic protocol handler. Because no knowledge of the protocol is built-in to the IOS, it must be told where the address field lives within the frame. That way IOS can correctly route the frames for this protocol.")


class _AsppPortEOFCharacter_Type(Integer32):
    """Custom type asppPortEOFCharacter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_AsppPortEOFCharacter_Type.__name__ = "Integer32"
_AsppPortEOFCharacter_Object = MibTableColumn
asppPortEOFCharacter = _AsppPortEOFCharacter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 5),
    _AsppPortEOFCharacter_Type()
)
asppPortEOFCharacter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortEOFCharacter.setStatus("current")
if mibBuilder.loadTexts:
    asppPortEOFCharacter.setDescription("Specifies the protocol character to use to delimit the end of a frame. The valid character is 0-255 and 256 indicates the object is not configured.")


class _AsppPortSOFCharacter_Type(Integer32):
    """Custom type asppPortSOFCharacter based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 256),
    )


_AsppPortSOFCharacter_Type.__name__ = "Integer32"
_AsppPortSOFCharacter_Object = MibTableColumn
asppPortSOFCharacter = _AsppPortSOFCharacter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 6),
    _AsppPortSOFCharacter_Type()
)
asppPortSOFCharacter.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortSOFCharacter.setStatus("current")
if mibBuilder.loadTexts:
    asppPortSOFCharacter.setDescription("Specifies the protocol character to use to delimit the beginning of a frame. The valid character is 0-255 and 256 indicates the object is not configured.")


class _AsppPortIgnoreSequenceNumber_Type(TruthValue):
    """Custom type asppPortIgnoreSequenceNumber based on TruthValue"""
    defaultValue = 2


_AsppPortIgnoreSequenceNumber_Type.__name__ = "TruthValue"
_AsppPortIgnoreSequenceNumber_Object = MibTableColumn
asppPortIgnoreSequenceNumber = _AsppPortIgnoreSequenceNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 7),
    _AsppPortIgnoreSequenceNumber_Type()
)
asppPortIgnoreSequenceNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortIgnoreSequenceNumber.setStatus("current")
if mibBuilder.loadTexts:
    asppPortIgnoreSequenceNumber.setDescription("Specifies whether the asp sequence numbers used to synchronize aspp traffic between head-end and tail-end routers should be ignored. This is enabled if there isn't a one to one correlation between commands and responses between the two routers.")


class _AsppPortRspTimer_Type(Integer32):
    """Custom type asppPortRspTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_AsppPortRspTimer_Type.__name__ = "Integer32"
_AsppPortRspTimer_Object = MibTableColumn
asppPortRspTimer = _AsppPortRspTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 8),
    _AsppPortRspTimer_Type()
)
asppPortRspTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortRspTimer.setStatus("current")
if mibBuilder.loadTexts:
    asppPortRspTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    asppPortRspTimer.setDescription("Specifies the amount of time the router will wait for a response to a packet before retransmission.")


class _AsppPortRxTimer_Type(Integer32):
    """Custom type asppPortRxTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 60),
    )


_AsppPortRxTimer_Type.__name__ = "Integer32"
_AsppPortRxTimer_Object = MibTableColumn
asppPortRxTimer = _AsppPortRxTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 9),
    _AsppPortRxTimer_Type()
)
asppPortRxTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortRxTimer.setStatus("current")
if mibBuilder.loadTexts:
    asppPortRxTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    asppPortRxTimer.setDescription("Specifies the maximum amount of time the router will wait for a complete packet to be received. It starts when an STX character is received.")


class _AsppPortHostTimer_Type(Integer32):
    """Custom type asppPortHostTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 120),
    )


_AsppPortHostTimer_Type.__name__ = "Integer32"
_AsppPortHostTimer_Object = MibTableColumn
asppPortHostTimer = _AsppPortHostTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 10),
    _AsppPortHostTimer_Type()
)
asppPortHostTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortHostTimer.setStatus("current")
if mibBuilder.loadTexts:
    asppPortHostTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    asppPortHostTimer.setDescription("Specifies the maximum amount of time the router will wait for a response to a terminal request from the host. It starts when a terminal request is forwarded to the host.")


class _AsppPortConnectTimer_Type(Integer32):
    """Custom type asppPortConnectTimer based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 30),
    )


_AsppPortConnectTimer_Type.__name__ = "Integer32"
_AsppPortConnectTimer_Object = MibTableColumn
asppPortConnectTimer = _AsppPortConnectTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 11),
    _AsppPortConnectTimer_Type()
)
asppPortConnectTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortConnectTimer.setStatus("current")
if mibBuilder.loadTexts:
    asppPortConnectTimer.setUnits("seconds")
if mibBuilder.loadTexts:
    asppPortConnectTimer.setDescription("Specifies the maximum amount of time the router will wait for the activation of the tunnel connection to the host to complete. It starts when a terminal requests a session with host.")


class _AsppPortRetryCount_Type(Integer32):
    """Custom type asppPortRetryCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_AsppPortRetryCount_Type.__name__ = "Integer32"
_AsppPortRetryCount_Object = MibTableColumn
asppPortRetryCount = _AsppPortRetryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 12),
    _AsppPortRetryCount_Type()
)
asppPortRetryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortRetryCount.setStatus("current")
if mibBuilder.loadTexts:
    asppPortRetryCount.setDescription("Specifies the maximum number of timers a packet will be retransmitted before the connection with the terminal will be disconnected.")


class _AsppPortDelayEnq_Type(Integer32):
    """Custom type asppPortDelayEnq based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_AsppPortDelayEnq_Type.__name__ = "Integer32"
_AsppPortDelayEnq_Object = MibTableColumn
asppPortDelayEnq = _AsppPortDelayEnq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 13),
    _AsppPortDelayEnq_Type()
)
asppPortDelayEnq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortDelayEnq.setStatus("current")
if mibBuilder.loadTexts:
    asppPortDelayEnq.setUnits("milliseconds")
if mibBuilder.loadTexts:
    asppPortDelayEnq.setDescription("Specifies the amount of time to wait after sending a connect packet to the the terminal before sending the ENQ to initiate a session")


class _AsppPortDisableEnq_Type(TruthValue):
    """Custom type asppPortDisableEnq based on TruthValue"""
    defaultValue = 2


_AsppPortDisableEnq_Type.__name__ = "TruthValue"
_AsppPortDisableEnq_Object = MibTableColumn
asppPortDisableEnq = _AsppPortDisableEnq_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 14),
    _AsppPortDisableEnq_Type()
)
asppPortDisableEnq.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortDisableEnq.setStatus("current")
if mibBuilder.loadTexts:
    asppPortDisableEnq.setDescription("Specifies whether sending of ENQ to initiate a session with the terminal is disabled.")


class _AsppPortSendAck_Type(TruthValue):
    """Custom type asppPortSendAck based on TruthValue"""
    defaultValue = 2


_AsppPortSendAck_Type.__name__ = "TruthValue"
_AsppPortSendAck_Object = MibTableColumn
asppPortSendAck = _AsppPortSendAck_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 15),
    _AsppPortSendAck_Type()
)
asppPortSendAck.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortSendAck.setStatus("current")
if mibBuilder.loadTexts:
    asppPortSendAck.setDescription("Specifies whether the router will send an ACK to acknowledge packets.")


class _AsppPortDirect_Type(TruthValue):
    """Custom type asppPortDirect based on TruthValue"""
    defaultValue = 2


_AsppPortDirect_Type.__name__ = "TruthValue"
_AsppPortDirect_Object = MibTableColumn
asppPortDirect = _AsppPortDirect_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 16),
    _AsppPortDirect_Type()
)
asppPortDirect.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortDirect.setStatus("current")
if mibBuilder.loadTexts:
    asppPortDirect.setDescription("Specifies whether the line mode is direct or dialed. If in direct the router will immediately send ENQ without waiting for AT commands")


class _AsppPortDCDAlways_Type(TruthValue):
    """Custom type asppPortDCDAlways based on TruthValue"""
    defaultValue = 2


_AsppPortDCDAlways_Type.__name__ = "TruthValue"
_AsppPortDCDAlways_Object = MibTableColumn
asppPortDCDAlways = _AsppPortDCDAlways_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 1, 1, 1, 1, 17),
    _AsppPortDCDAlways_Type()
)
asppPortDCDAlways.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    asppPortDCDAlways.setStatus("current")
if mibBuilder.loadTexts:
    asppPortDCDAlways.setDescription("Specifies whether DCD should always be asserted or asserted only when the connection is active.")
_AsppMibConformance_ObjectIdentity = ObjectIdentity
asppMibConformance = _AsppMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3)
)
_AsppMibCompliances_ObjectIdentity = ObjectIdentity
asppMibCompliances = _AsppMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 1)
)
_AsppMibGroups_ObjectIdentity = ObjectIdentity
asppMibGroups = _AsppMibGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 2)
)

# Managed Objects groups

asppPortsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 2, 1)
)
asppPortsGroup.setObjects(
      *(("CISCO-ASPP-MIB", "asppPortProtocol"),
        ("CISCO-ASPP-MIB", "asppPortRole"),
        ("CISCO-ASPP-MIB", "asppPortReceiveInterFrameTimeout"),
        ("CISCO-ASPP-MIB", "asppPortDeviceAddressOffset"))
)
if mibBuilder.loadTexts:
    asppPortsGroup.setStatus("current")
if mibBuilder.loadTexts:
    asppPortsGroup.setDescription("A collection of objects providing information about interfaces that run asynchronous security protocols.")

asppPortsGenericGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 2, 2)
)
asppPortsGenericGroup.setObjects(
      *(("CISCO-ASPP-MIB", "asppPortEOFCharacter"),
        ("CISCO-ASPP-MIB", "asppPortSOFCharacter"),
        ("CISCO-ASPP-MIB", "asppPortIgnoreSequenceNumber"))
)
if mibBuilder.loadTexts:
    asppPortsGenericGroup.setStatus("current")
if mibBuilder.loadTexts:
    asppPortsGenericGroup.setDescription("A collection of objects providing information about interfaces that run asynchronous generic protocols.")

asppPortsAposGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 2, 3)
)
asppPortsAposGroup.setObjects(
      *(("CISCO-ASPP-MIB", "asppPortRspTimer"),
        ("CISCO-ASPP-MIB", "asppPortRxTimer"),
        ("CISCO-ASPP-MIB", "asppPortHostTimer"),
        ("CISCO-ASPP-MIB", "asppPortConnectTimer"),
        ("CISCO-ASPP-MIB", "asppPortRetryCount"),
        ("CISCO-ASPP-MIB", "asppPortDelayEnq"),
        ("CISCO-ASPP-MIB", "asppPortDisableEnq"),
        ("CISCO-ASPP-MIB", "asppPortSendAck"),
        ("CISCO-ASPP-MIB", "asppPortDirect"),
        ("CISCO-ASPP-MIB", "asppPortDCDAlways"))
)
if mibBuilder.loadTexts:
    asppPortsAposGroup.setStatus("current")
if mibBuilder.loadTexts:
    asppPortsAposGroup.setDescription("A collection of objects providing information about interfaces that run asynchronous protocol to communicate to Point of Sale protocols.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

asppMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 1, 1)
)
asppMibCompliance.setObjects(
    ("CISCO-ASPP-MIB", "asppPortsGroup")
)
if mibBuilder.loadTexts:
    asppMibCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    asppMibCompliance.setDescription("The compliance statement for ASP.")

asppMibComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 55, 3, 1, 2)
)
asppMibComplianceRev1.setObjects(
      *(("CISCO-ASPP-MIB", "asppPortsGroup"),
        ("CISCO-ASPP-MIB", "asppPortsGenericGroup"),
        ("CISCO-ASPP-MIB", "asppPortsAposGroup"))
)
if mibBuilder.loadTexts:
    asppMibComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    asppMibComplianceRev1.setDescription("The compliance statement for ASP.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ASPP-MIB",
    **{"ciscoAsppMIB": ciscoAsppMIB,
       "asppObjects": asppObjects,
       "asppPorts": asppPorts,
       "asppPortTable": asppPortTable,
       "asppPortEntry": asppPortEntry,
       "asppPortProtocol": asppPortProtocol,
       "asppPortRole": asppPortRole,
       "asppPortReceiveInterFrameTimeout": asppPortReceiveInterFrameTimeout,
       "asppPortDeviceAddressOffset": asppPortDeviceAddressOffset,
       "asppPortEOFCharacter": asppPortEOFCharacter,
       "asppPortSOFCharacter": asppPortSOFCharacter,
       "asppPortIgnoreSequenceNumber": asppPortIgnoreSequenceNumber,
       "asppPortRspTimer": asppPortRspTimer,
       "asppPortRxTimer": asppPortRxTimer,
       "asppPortHostTimer": asppPortHostTimer,
       "asppPortConnectTimer": asppPortConnectTimer,
       "asppPortRetryCount": asppPortRetryCount,
       "asppPortDelayEnq": asppPortDelayEnq,
       "asppPortDisableEnq": asppPortDisableEnq,
       "asppPortSendAck": asppPortSendAck,
       "asppPortDirect": asppPortDirect,
       "asppPortDCDAlways": asppPortDCDAlways,
       "asppMibConformance": asppMibConformance,
       "asppMibCompliances": asppMibCompliances,
       "asppMibCompliance": asppMibCompliance,
       "asppMibComplianceRev1": asppMibComplianceRev1,
       "asppMibGroups": asppMibGroups,
       "asppPortsGroup": asppPortsGroup,
       "asppPortsGenericGroup": asppPortsGenericGroup,
       "asppPortsAposGroup": asppPortsAposGroup}
)
