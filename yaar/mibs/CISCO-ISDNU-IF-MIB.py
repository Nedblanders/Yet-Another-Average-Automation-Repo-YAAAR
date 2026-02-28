# SNMP MIB module (CISCO-ISDNU-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ISDNU-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:38:59 2026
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

ciscoIsdnuIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18)
)
if mibBuilder.loadTexts:
    ciscoIsdnuIfMIB.setLastUpdated("9603180000Z")
if mibBuilder.loadTexts:
    ciscoIsdnuIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIsdnuIfMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-isdn@cisco.com")
if mibBuilder.loadTexts:
    ciscoIsdnuIfMIB.setDescription("ISDN BRI integrated U Interface MIB module. This MIB manages the ISDN BRI integrated U Interface in the router. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiuIfObjects_ObjectIdentity = ObjectIdentity
ciuIfObjects = _CiuIfObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1)
)
_CiuInterface_ObjectIdentity = ObjectIdentity
ciuInterface = _CiuInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1)
)
_CiuIfStaticConfigTable_Object = MibTable
ciuIfStaticConfigTable = _CiuIfStaticConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciuIfStaticConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfStaticConfigTable.setDescription("The ISDN BRI integrated U interface Static Configuration Table. It contains items that are statically configured by reading configuration from hardware and can not be changed by end user without physically changing the U Interface.")
_CiuIfStaticConfigEntry_Object = MibTableRow
ciuIfStaticConfigEntry = _CiuIfStaticConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 1, 1)
)
ciuIfStaticConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciuIfStaticConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfStaticConfigEntry.setDescription("An entry in the static configuration table for each ISDN BRI integrated U interface.")


class _CiuIfType_Type(Integer32):
    """Custom type ciuIfType based on Integer32"""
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
        *(("other", 1),
          ("addOnU", 2),
          ("onBoardU", 3),
          ("onBoardIntegUandSTPort", 4),
          ("addOnIntegUandSTPort", 5))
    )


_CiuIfType_Type.__name__ = "Integer32"
_CiuIfType_Object = MibTableColumn
ciuIfType = _CiuIfType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 1, 1, 1),
    _CiuIfType_Type()
)
ciuIfType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfType.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfType.setDescription("Specifies the type of ISDN BRI integrated U interface. other - none of the following. addOnU - An add-On card with ISDN BRI integrated U interface. onBoardU - An on board ISDN BRI integrated U interface onBoardIntegUandSTPort - An on board BRI integrated U interface with external S/T ports. addOnIntegUandSTPort - An add-on card with ISDN BRI integrated U interface and S/T port. ")
_CiuIfStatusTable_Object = MibTable
ciuIfStatusTable = _CiuIfStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciuIfStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfStatusTable.setDescription("The ISDN BRI integrated U interface Status Table. Contains information about the status of the ISDN U interface, including the error statistics and current active EOC (Embedded operations channel) commands from CO (Central office). ")
_CiuIfStatusEntry_Object = MibTableRow
ciuIfStatusEntry = _CiuIfStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1)
)
ciuIfStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ciuIfStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfStatusEntry.setDescription("An entry in the status table for each ISDN BRI integrated U interface.")


class _CiuIfStatus_Type(Integer32):
    """Custom type ciuIfStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("activated", 1),
          ("activationPending", 2),
          ("deactivated", 3))
    )


_CiuIfStatus_Type.__name__ = "Integer32"
_CiuIfStatus_Object = MibTableColumn
ciuIfStatus = _CiuIfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1, 1),
    _CiuIfStatus_Type()
)
ciuIfStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfStatus.setDescription("This object contains the operation status of the ISDN BRI integrated U interface. activated - The ISDN U interface is activated. The interface is active and data can be transmitted and received through the interface. activationPending - The ISDN U interface is in activation pending state. Either the CO or the router has initiated activation of U interface, but activation has not yet completed. Data cannot be transmitted or received. deactivated - The ISDN U interface is deactivated. The ISDN line to the CO is deactivated. Data cannot be transmitted or received on the ISDN U interface. ")


class _CiuIfEocCommand_Type(DisplayString):
    """Custom type ciuIfEocCommand based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 48),
    )


_CiuIfEocCommand_Type.__name__ = "DisplayString"
_CiuIfEocCommand_Object = MibTableColumn
ciuIfEocCommand = _CiuIfEocCommand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1, 2),
    _CiuIfEocCommand_Type()
)
ciuIfEocCommand.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfEocCommand.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfEocCommand.setReference("ANSI T1.601-1992: Sections 8.3 Embedded operations channel (eoc) functions")
if mibBuilder.loadTexts:
    ciuIfEocCommand.setDescription("The last EOC command sent by Central Office; the ECO command supports operations communications needs between the network and ISDN U interface.")


class _CiuIfOverHeadBits_Type(OctetString):
    """Custom type ciuIfOverHeadBits based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(8, 8),
    )
    fixed_length = 8


_CiuIfOverHeadBits_Type.__name__ = "OctetString"
_CiuIfOverHeadBits_Object = MibTableColumn
ciuIfOverHeadBits = _CiuIfOverHeadBits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1, 3),
    _CiuIfOverHeadBits_Type()
)
ciuIfOverHeadBits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfOverHeadBits.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfOverHeadBits.setReference("ANSI T1.601-1992: Sections 8.2 Overhead bit functions")
if mibBuilder.loadTexts:
    ciuIfOverHeadBits.setDescription("This object describes 5 attributes of Overhead bits. The Overhead bits contains the ISDN U interface transceiver operations and maintenance functions that are handled by M4, M5 and M6 bits in the superframe. These bits are described as follows: act - start-up bit; this bit is set to binary ONE by the network as a part of the start-up sequence to communicate readiness for layer-2 communication. dea - turn-off bit; this bit is set to binary ZERO by the network to communicate to the NT its intention to turn off. febe - Far End Block Error bit; this bit is set to binary ONE if there are no error in the superframe and binary ZERO if the superframe contains an error. uoa - U interface only activation bit; This bit is set to binary ONE if the S/T interface should be activated. Otherwise, this bit should be set to binary ZERO. aib - Alarm indication bit; this bit is set to binary ONE if the transmission path for D, B1, and B2 channels has been established all the way to the local exchange. Otherwise, this bit is set to binary ZERO. ")
_CiuIfFebeErrors_Type = Counter32
_CiuIfFebeErrors_Object = MibTableColumn
ciuIfFebeErrors = _CiuIfFebeErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1, 4),
    _CiuIfFebeErrors_Type()
)
ciuIfFebeErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfFebeErrors.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfFebeErrors.setDescription("Number of Far End Block Errors (FEBE) detected since last boot. Whenever the CO (Central Office) receives a block of data from the router with a CRC error, the FEBE count is incremented by one.")
_CiuIfNebeErrors_Type = Counter32
_CiuIfNebeErrors_Object = MibTableColumn
ciuIfNebeErrors = _CiuIfNebeErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1, 5),
    _CiuIfNebeErrors_Type()
)
ciuIfNebeErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfNebeErrors.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfNebeErrors.setDescription("Number of Near End Block Errors (NEBE) detected since last boot. Whenever the U transceiver receives a block of data with a CRC error, the NEBE count is incremented by one.")


class _CiuIfLoopStatus_Type(Integer32):
    """Custom type ciuIfLoopStatus based on Integer32"""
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
          ("type2Loopback", 2),
          ("type3Loopback", 3),
          ("ntQuietMode", 4),
          ("ilmtMode", 5))
    )


_CiuIfLoopStatus_Type.__name__ = "Integer32"
_CiuIfLoopStatus_Object = MibTableColumn
ciuIfLoopStatus = _CiuIfLoopStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 1, 2, 1, 6),
    _CiuIfLoopStatus_Type()
)
ciuIfLoopStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfLoopStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfLoopStatus.setReference("ANSI T1.601-1992: Sections 6.5 NT maintence modes")
if mibBuilder.loadTexts:
    ciuIfLoopStatus.setDescription("Current ISDN BRI integrated U interface Loop status and NT maintenance mode. The definition of maintenance modes are as follows: none - The U interface is not in either Loopback or maintenance mode. type2Loopback - Type 2 (CO to U interface) Loopback mode; this mode is set to perform the loopback between CO and the ISDN BRI integrated U interface. type3Loopback - Type 3 (processor to U interface) Loopback mode; this mode is set by router to perform the loopback between the router processor and the ISDN BRI integrated U interface. ntQuietMode - NT quiet mode; this mode is set by CO for metallic loop tests. In the NT quiet mode, the ISDN U interface will not attempt a start-up or will not initiate transmission during metallic loop tests conducted by the network. ilmtMode - Insertion loss measurement test (ILMT); this mode is set by CO for the Insertion loss measurement test. The insertion loss measurement test will cause a known test signal to be generated by the NT. This test will be used in network measurements of DSL (Digital Subscriber Line) transmission characteristics. ")
_CiuIfExternalSTPort_ObjectIdentity = ObjectIdentity
ciuIfExternalSTPort = _CiuIfExternalSTPort_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 2)
)
_CiuIfExternalSTPortStatusTable_Object = MibTable
ciuIfExternalSTPortStatusTable = _CiuIfExternalSTPortStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciuIfExternalSTPortStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfExternalSTPortStatusTable.setDescription("The external S/T port status table. It contains the operation status of the external ISDN S/T ports.")
_CiuIfExternalSTPortStatusEntry_Object = MibTableRow
ciuIfExternalSTPortStatusEntry = _CiuIfExternalSTPortStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 2, 1, 1)
)
ciuIfExternalSTPortStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ISDNU-IF-MIB", "ciuIfExternalSTPortNumber"),
)
if mibBuilder.loadTexts:
    ciuIfExternalSTPortStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfExternalSTPortStatusEntry.setDescription("An entry in the status table for each external ISDN S/T port.")


class _CiuIfExternalSTPortNumber_Type(Integer32):
    """Custom type ciuIfExternalSTPortNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CiuIfExternalSTPortNumber_Type.__name__ = "Integer32"
_CiuIfExternalSTPortNumber_Object = MibTableColumn
ciuIfExternalSTPortNumber = _CiuIfExternalSTPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 2, 1, 1, 1),
    _CiuIfExternalSTPortNumber_Type()
)
ciuIfExternalSTPortNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciuIfExternalSTPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfExternalSTPortNumber.setDescription("The external ISDN S/T port number.")


class _CiuIfExternalSTPortStatus_Type(Integer32):
    """Custom type ciuIfExternalSTPortStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("activated", 1),
          ("activationPending", 2),
          ("deactivated", 3))
    )


_CiuIfExternalSTPortStatus_Type.__name__ = "Integer32"
_CiuIfExternalSTPortStatus_Object = MibTableColumn
ciuIfExternalSTPortStatus = _CiuIfExternalSTPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 2, 1, 1, 2),
    _CiuIfExternalSTPortStatus_Type()
)
ciuIfExternalSTPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciuIfExternalSTPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfExternalSTPortStatus.setDescription("This object contains the operation status of the external ISDN S/T port. activated - The external ISDN S/T port is activated. The port is active and data can be transmitted and received on the port. activationPending - The external ISDN S/T port is in activation pending state. Either the CO or the router has initiated activation of the port, but activation has not yet completed. Data cannot be transmitted or received. deactivated - The external ISDN S/T port is deactivated. Either no ISDN device is attached to the external S/T port or the ISDN line to the CO is deactivated. Data cannot be transmitted or received on the S/T port. ")
_CiuIfMIBNotificationEnables_ObjectIdentity = ObjectIdentity
ciuIfMIBNotificationEnables = _CiuIfMIBNotificationEnables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 3)
)


class _CiuIfEnableULoopStatusNotification_Type(TruthValue):
    """Custom type ciuIfEnableULoopStatusNotification based on TruthValue"""
    defaultValue = 2


_CiuIfEnableULoopStatusNotification_Type.__name__ = "TruthValue"
_CiuIfEnableULoopStatusNotification_Object = MibScalar
ciuIfEnableULoopStatusNotification = _CiuIfEnableULoopStatusNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 1, 3, 1),
    _CiuIfEnableULoopStatusNotification_Type()
)
ciuIfEnableULoopStatusNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciuIfEnableULoopStatusNotification.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfEnableULoopStatusNotification.setDescription("Indicates whether or not an ISDN BRI integrated U interface Loop status notification (ciuIfLoopStatusNotification) will be generated by this router.")
_CiuIfMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciuIfMIBNotificationPrefix = _CiuIfMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 2)
)
_CiuIfMIBNotifications_ObjectIdentity = ObjectIdentity
ciuIfMIBNotifications = _CiuIfMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 2, 0)
)
_CiuIfMIBConformance_ObjectIdentity = ObjectIdentity
ciuIfMIBConformance = _CiuIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 3)
)
_CiuIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciuIfMIBCompliances = _CiuIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 3, 1)
)
_CiuIfMIBGroups_ObjectIdentity = ObjectIdentity
ciuIfMIBGroups = _CiuIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 3, 2)
)

# Managed Objects groups

ciuIfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 3, 2, 1)
)
ciuIfMIBGroup.setObjects(
      *(("CISCO-ISDNU-IF-MIB", "ciuIfType"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfStatus"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfEocCommand"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfOverHeadBits"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfFebeErrors"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfNebeErrors"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfLoopStatus"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfExternalSTPortStatus"),
        ("CISCO-ISDNU-IF-MIB", "ciuIfEnableULoopStatusNotification"))
)
if mibBuilder.loadTexts:
    ciuIfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciuIfMIBGroup.setDescription("The collection of objects providing information about the Cisco ISDN BRI integrated U interface.")


# Notification objects

ciuIfLoopStatusNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 2, 0, 1)
)
ciuIfLoopStatusNotification.setObjects(
    ("CISCO-ISDNU-IF-MIB", "ciuIfLoopStatus")
)
if mibBuilder.loadTexts:
    ciuIfLoopStatusNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuIfLoopStatusNotification.setDescription(" A ciuIfLoopStatusNotification is sent when there is a change in ciscoIsdnuIfLoopStatus object. The status change occurs when the ISDN BRI integrated U interface enters into or exits from Loopback or Maintenance modes. ")


# Notifications groups


# Agent capabilities


# Module compliance

ciuIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 18, 3, 1, 1)
)
ciuIfMIBCompliance.setObjects(
    ("CISCO-ISDNU-IF-MIB", "ciuIfMIBGroup")
)
if mibBuilder.loadTexts:
    ciuIfMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciuIfMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco ISDN BRI integrated U interface MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ISDNU-IF-MIB",
    **{"ciscoIsdnuIfMIB": ciscoIsdnuIfMIB,
       "ciuIfObjects": ciuIfObjects,
       "ciuInterface": ciuInterface,
       "ciuIfStaticConfigTable": ciuIfStaticConfigTable,
       "ciuIfStaticConfigEntry": ciuIfStaticConfigEntry,
       "ciuIfType": ciuIfType,
       "ciuIfStatusTable": ciuIfStatusTable,
       "ciuIfStatusEntry": ciuIfStatusEntry,
       "ciuIfStatus": ciuIfStatus,
       "ciuIfEocCommand": ciuIfEocCommand,
       "ciuIfOverHeadBits": ciuIfOverHeadBits,
       "ciuIfFebeErrors": ciuIfFebeErrors,
       "ciuIfNebeErrors": ciuIfNebeErrors,
       "ciuIfLoopStatus": ciuIfLoopStatus,
       "ciuIfExternalSTPort": ciuIfExternalSTPort,
       "ciuIfExternalSTPortStatusTable": ciuIfExternalSTPortStatusTable,
       "ciuIfExternalSTPortStatusEntry": ciuIfExternalSTPortStatusEntry,
       "ciuIfExternalSTPortNumber": ciuIfExternalSTPortNumber,
       "ciuIfExternalSTPortStatus": ciuIfExternalSTPortStatus,
       "ciuIfMIBNotificationEnables": ciuIfMIBNotificationEnables,
       "ciuIfEnableULoopStatusNotification": ciuIfEnableULoopStatusNotification,
       "ciuIfMIBNotificationPrefix": ciuIfMIBNotificationPrefix,
       "ciuIfMIBNotifications": ciuIfMIBNotifications,
       "ciuIfLoopStatusNotification": ciuIfLoopStatusNotification,
       "ciuIfMIBConformance": ciuIfMIBConformance,
       "ciuIfMIBCompliances": ciuIfMIBCompliances,
       "ciuIfMIBCompliance": ciuIfMIBCompliance,
       "ciuIfMIBGroups": ciuIfMIBGroups,
       "ciuIfMIBGroup": ciuIfMIBGroup}
)
