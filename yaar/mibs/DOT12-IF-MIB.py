# SNMP MIB module (DOT12-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\DOT12-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:28:42 2026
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
 transmission) = mibBuilder.importSymbols(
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
    "transmission")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

dot12MIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 45)
)
if mibBuilder.loadTexts:
    dot12MIB.setLastUpdated("9602220452Z")
if mibBuilder.loadTexts:
    dot12MIB.setOrganization("IETF 100VG-AnyLAN MIB Working Group")
if mibBuilder.loadTexts:
    dot12MIB.setContactInfo(" John Flick Postal: Hewlett Packard Company 8000 Foothills Blvd. M/S 5556 Roseville, CA 95747-5556 Tel: +1 916 785 4018 Fax: +1 916 785 3583 E-mail: johnf@hprnd.rose.hp.com")
if mibBuilder.loadTexts:
    dot12MIB.setDescription("This MIB module describes objects for managing IEEE 802.12 interfaces.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dot12MIBObjects_ObjectIdentity = ObjectIdentity
dot12MIBObjects = _Dot12MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 45, 1)
)
_Dot12ConfigTable_Object = MibTable
dot12ConfigTable = _Dot12ConfigTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1)
)
if mibBuilder.loadTexts:
    dot12ConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    dot12ConfigTable.setDescription("Configuration information for a collection of 802.12 interfaces attached to a particular system.")
_Dot12ConfigEntry_Object = MibTableRow
dot12ConfigEntry = _Dot12ConfigEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1)
)
dot12ConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dot12ConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot12ConfigEntry.setDescription("Configuration for a particular interface to an 802.12 medium.")


class _Dot12CurrentFramingType_Type(Integer32):
    """Custom type dot12CurrentFramingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("frameType88023", 1),
          ("frameType88025", 2),
          ("frameTypeUnknown", 3))
    )


_Dot12CurrentFramingType_Type.__name__ = "Integer32"
_Dot12CurrentFramingType_Object = MibTableColumn
dot12CurrentFramingType = _Dot12CurrentFramingType_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 1),
    _Dot12CurrentFramingType_Type()
)
dot12CurrentFramingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12CurrentFramingType.setStatus("current")
if mibBuilder.loadTexts:
    dot12CurrentFramingType.setDescription("When dot12DesiredFramingType is one of 'frameType88023' or 'frameType88025', this is the type of framing asserted by the interface. When dot12DesiredFramingType is 'frameTypeEither', dot12CurrentFramingType shall be one of 'frameType88023' or 'frameType88025' when the dot12Status is 'opened'. When the dot12Status is anything other than 'opened', dot12CurrentFramingType shall take the value of 'frameTypeUnknown'.")


class _Dot12DesiredFramingType_Type(Integer32):
    """Custom type dot12DesiredFramingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("frameType88023", 1),
          ("frameType88025", 2),
          ("frameTypeEither", 3))
    )


_Dot12DesiredFramingType_Type.__name__ = "Integer32"
_Dot12DesiredFramingType_Object = MibTableColumn
dot12DesiredFramingType = _Dot12DesiredFramingType_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 2),
    _Dot12DesiredFramingType_Type()
)
dot12DesiredFramingType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot12DesiredFramingType.setStatus("current")
if mibBuilder.loadTexts:
    dot12DesiredFramingType.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aDesiredFramingType.")
if mibBuilder.loadTexts:
    dot12DesiredFramingType.setDescription("The type of framing which will be requested by the interface during the next interface MAC initialization or open action. In master mode, this is the framing mode which will be granted by the interface. Note that for a master mode interface, this object must be equal to 'frameType88023' or 'frameType88025', since a master mode interface cannot grant 'frameTypeEither'.")


class _Dot12FramingCapability_Type(Integer32):
    """Custom type dot12FramingCapability based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("frameType88023", 1),
          ("frameType88025", 2),
          ("frameTypeEither", 3))
    )


_Dot12FramingCapability_Type.__name__ = "Integer32"
_Dot12FramingCapability_Object = MibTableColumn
dot12FramingCapability = _Dot12FramingCapability_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 3),
    _Dot12FramingCapability_Type()
)
dot12FramingCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12FramingCapability.setStatus("current")
if mibBuilder.loadTexts:
    dot12FramingCapability.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aFramingCapability.")
if mibBuilder.loadTexts:
    dot12FramingCapability.setDescription("The type of framing this interface is capable of supporting.")


class _Dot12DesiredPromiscStatus_Type(Integer32):
    """Custom type dot12DesiredPromiscStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("singleAddressMode", 1),
          ("promiscuousMode", 2))
    )


_Dot12DesiredPromiscStatus_Type.__name__ = "Integer32"
_Dot12DesiredPromiscStatus_Object = MibTableColumn
dot12DesiredPromiscStatus = _Dot12DesiredPromiscStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 4),
    _Dot12DesiredPromiscStatus_Type()
)
dot12DesiredPromiscStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot12DesiredPromiscStatus.setStatus("current")
if mibBuilder.loadTexts:
    dot12DesiredPromiscStatus.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aDesiredPromiscuousStatus.")
if mibBuilder.loadTexts:
    dot12DesiredPromiscStatus.setDescription("This object is used to select the promiscuous mode that this interface will request in the next training packet issued on this interface. Whether the repeater grants the requested mode must be verified by examining the state of the PP bits in the corresponding instance of dot12LastTrainingConfig. In master mode, this object controls whether or not promiscuous mode will be granted by the interface when requested by the lower level device. Note that this object indicates the desired mode for the next time the interface trains. The currently active mode will be reflected in dot12LastTrainingConfig and in ifPromiscuousMode.")


class _Dot12TrainingVersion_Type(Integer32):
    """Custom type dot12TrainingVersion based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )


_Dot12TrainingVersion_Type.__name__ = "Integer32"
_Dot12TrainingVersion_Object = MibTableColumn
dot12TrainingVersion = _Dot12TrainingVersion_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 5),
    _Dot12TrainingVersion_Type()
)
dot12TrainingVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12TrainingVersion.setStatus("current")
if mibBuilder.loadTexts:
    dot12TrainingVersion.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aMACVersion.")
if mibBuilder.loadTexts:
    dot12TrainingVersion.setDescription("The value that will be used in the version bits (vvv bits) in training frames on this interface. This is the highest version number supported by this MAC.")


class _Dot12LastTrainingConfig_Type(OctetString):
    """Custom type dot12LastTrainingConfig based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(2, 2),
    )
    fixed_length = 2


_Dot12LastTrainingConfig_Type.__name__ = "OctetString"
_Dot12LastTrainingConfig_Object = MibTableColumn
dot12LastTrainingConfig = _Dot12LastTrainingConfig_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 6),
    _Dot12LastTrainingConfig_Type()
)
dot12LastTrainingConfig.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12LastTrainingConfig.setStatus("current")
if mibBuilder.loadTexts:
    dot12LastTrainingConfig.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aLastTrainingConfig.")
if mibBuilder.loadTexts:
    dot12LastTrainingConfig.setDescription("This 16 bit field contains the configuration bits from the most recent error-free training frame received during training on this interface. Training request frames are received when in master mode, while training response frames are received in slave mode. On master mode interfaces, this object contains the contents of the requested configuration field of the most recent training request frame. On slave mode interfaces, this object contains the contents of the allowed configuration field of the most recent training response frame. The format of the current version of this field is described in section 3.8. Please refer to the most recent version of the IEEE 802.12 standard for the most up-to-date definition of the format of this object.")


class _Dot12Commands_Type(Integer32):
    """Custom type dot12Commands based on Integer32"""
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
        *(("noOp", 1),
          ("open", 2),
          ("reset", 3),
          ("close", 4))
    )


_Dot12Commands_Type.__name__ = "Integer32"
_Dot12Commands_Object = MibTableColumn
dot12Commands = _Dot12Commands_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 7),
    _Dot12Commands_Type()
)
dot12Commands.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot12Commands.setStatus("current")
if mibBuilder.loadTexts:
    dot12Commands.setReference("IEEE Standard 802.12-1995, 13.2.5.2.2, acOpen, acClose, acInitializeMAC. Also, RFC1231 IEEE802.5 Token Ring MIB, dot5Commands.")
if mibBuilder.loadTexts:
    dot12Commands.setDescription("If the current value of dot12Status is 'closed', setting the value of this object to 'open' will change the corresponding instance of MIB-II's ifAdminStatus to 'up', cause this interface to enter the 'opening' state, and will cause training to be initiated on this interface. The progress and success of the open is given by the values of the dot12Status object. Setting this object to 'open' when dot12Status has a value other than 'closed' has no effect. Setting the corresponding instance of ifAdminStatus to 'up' when the current value of dot12Status is 'closed' will have the same effect as setting this object to 'open'. Setting ifAdminStatus to 'up' when dot12Status has a value other than 'closed' has no effect. Setting the value of this object to 'close' will move this interface into the 'closed' state and cause all transmit and receive actions to stop. This object will then have to be set to 'open' in order to reinitiate training. Setting the corresponding instance of ifAdminStatus to 'down' will have the same effect as setting this object to 'close'. Setting the value of this object to 'reset' when the current value of dot12Status has a value other than 'closed' will reset the interface. On a reset, all MIB counters should retain their values. This will cause the MAC to initiate an acInitializeMAC action as specified in IEEE 802.12. This will cause training to be reinitiated on this interface. Setting this object to 'reset' when dot12Status has a value of 'closed' has no effect. Setting this object to 'reset' has no effect on the corresponding instance of ifAdminStatus. Setting the value of this object to 'noOp' has no effect. When read, this object will always have a value of 'noOp'.")


class _Dot12Status_Type(Integer32):
    """Custom type dot12Status based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("opened", 1),
          ("closed", 2),
          ("opening", 3),
          ("openFailure", 5),
          ("linkFailure", 6))
    )


_Dot12Status_Type.__name__ = "Integer32"
_Dot12Status_Object = MibTableColumn
dot12Status = _Dot12Status_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 8),
    _Dot12Status_Type()
)
dot12Status.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12Status.setStatus("current")
if mibBuilder.loadTexts:
    dot12Status.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aMACStatus.")
if mibBuilder.loadTexts:
    dot12Status.setDescription("The current interface status with respect to training. One of the following values: opened - Training has completed successfully. closed - MAC has been disabled by setting dot12Commands to 'close'. opening - MAC is in training. Training signals have been received. openFailure - Passed 24 error-free packets, but there is a problem, noted in the training configuration bits (dot12LastTrainingConfig). linkFailure - Training signals not received, or could not pass 24 error-free packets. Whenever the dot12Commands object is set to 'close' or ifAdminStatus is set to 'down', the MAC will go silent, dot12Status will be 'closed', and ifOperStatus will be 'down'. When the value of this object is equal to 'closed' and the dot12Commands object is set to 'open' or the ifAdminStatus object is set to 'up', training will be initiated on this interface. When the value of this object is not equal to 'closed' and the dot12Commands object is set to 'reset', training will be reinitiated on this interface. Note that sets of some other objects (e.g. dot12ControlMode) or external events (e.g. MAC protocol violations) may also cause training to be reinitiated on this interface. When training is initiated or reinitiated on an interface, the end node will send Training_Up to the master and initially go to the 'linkFailure' state and ifOperStatus will go to 'down'. When the master sends back Training_Down, dot12Status will change to the 'opening' state, and training packets will be transferred. After all of the training packets have been passed, dot12Status will change to 'linkFailure' if 24 consecutive error-free packets were not passed, 'opened' if 24 consecutive error-free packets were passed and the training configuration bits were OK, or 'openFailure' if there were 24 consecutive error-free packets, but there was a problem with the training configuration bits. When in the 'openFailure' state, the dot12LastTrainingConfig object will contain the configuration bits from the last training packet which can be examined to determine the exact reason for the training configuration failure. If training did not succeed (dot12Status is 'linkFailure' or 'openFailure), the entire process will be restarted after MAC_Retraining_Delay_Timer seconds. If training does succeed (dot12Status changes to 'opened'), ifOperStatus will change to 'up'. If training does not succeed (dot12Status changes to 'linkFailure' or 'openFailure'), ifOperStatus will remain 'down'.")


class _Dot12ControlMode_Type(Integer32):
    """Custom type dot12ControlMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("masterMode", 1),
          ("slaveMode", 2),
          ("learn", 3))
    )


_Dot12ControlMode_Type.__name__ = "Integer32"
_Dot12ControlMode_Object = MibTableColumn
dot12ControlMode = _Dot12ControlMode_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 1, 1, 9),
    _Dot12ControlMode_Type()
)
dot12ControlMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dot12ControlMode.setStatus("current")
if mibBuilder.loadTexts:
    dot12ControlMode.setDescription("This object is used to configure and report whether or not this interface is operating in master mode. In a Demand Priority network, end node interfaces typically operate in slave mode, while switch interfaces may control the Demand Priority protocol and operate in master mode. This object may be implemented as a read-only object by those agents and interfaces that do not implement software control of master mode. In particular, interfaces that cannot operate in master mode, and interfaces on which master mode is controlled by a pushbutton on the device, should implement this object read-only. Some interfaces do not require network management configuration of this feature and can autosense whether to use master mode or slave mode. The value 'learn' is used for that purpose. While autosense is taking place, the value 'learn' is returned. A network management operation which modifies the value of dot12ControlMode causes the interface to retrain.")
_Dot12StatTable_Object = MibTable
dot12StatTable = _Dot12StatTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2)
)
if mibBuilder.loadTexts:
    dot12StatTable.setStatus("current")
if mibBuilder.loadTexts:
    dot12StatTable.setDescription("Statistics for a collection of 802.12 interfaces attached to a particular system.")
_Dot12StatEntry_Object = MibTableRow
dot12StatEntry = _Dot12StatEntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1)
)
dot12StatEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    dot12StatEntry.setStatus("current")
if mibBuilder.loadTexts:
    dot12StatEntry.setDescription("Statistics for a particular interface to an 802.12 medium. The receive statistics in this table apply only to packets received by this station (i.e., packets whose destination address is either the local station address, the broadcast address, or a multicast address that this station is receiving, unless the station is in promiscuous mode).")
_Dot12InHighPriorityFrames_Type = Counter32
_Dot12InHighPriorityFrames_Object = MibTableColumn
dot12InHighPriorityFrames = _Dot12InHighPriorityFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 1),
    _Dot12InHighPriorityFrames_Type()
)
dot12InHighPriorityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InHighPriorityFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot12InHighPriorityFrames.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aHighPriorityFramesReceived.")
if mibBuilder.loadTexts:
    dot12InHighPriorityFrames.setDescription("This object is a count of high priority frames that have been received on this interface. Includes both good and bad high priority frames, as well as high priority training frames. Does not include normal priority frames which were priority promoted.")
_Dot12InHighPriorityOctets_Type = Counter32
_Dot12InHighPriorityOctets_Object = MibTableColumn
dot12InHighPriorityOctets = _Dot12InHighPriorityOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 2),
    _Dot12InHighPriorityOctets_Type()
)
dot12InHighPriorityOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InHighPriorityOctets.setStatus("current")
if mibBuilder.loadTexts:
    dot12InHighPriorityOctets.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aHighPriorityOctetsReceived.")
if mibBuilder.loadTexts:
    dot12InHighPriorityOctets.setDescription("This object is a count of the number of octets contained in high priority frames that have been received on this interface. This counter is incremented by OctetCount for each frame received on this interface which is counted by dot12InHighPriorityFrames. Note that this counter will roll over very quickly. It is provided for backward compatibility for Network Management protocols that do not support 64 bit counters (e.g. SNMP version 1).")
_Dot12InNormPriorityFrames_Type = Counter32
_Dot12InNormPriorityFrames_Object = MibTableColumn
dot12InNormPriorityFrames = _Dot12InNormPriorityFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 3),
    _Dot12InNormPriorityFrames_Type()
)
dot12InNormPriorityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InNormPriorityFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot12InNormPriorityFrames.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aNormalPriorityFramesReceived.")
if mibBuilder.loadTexts:
    dot12InNormPriorityFrames.setDescription("This object is a count of normal priority frames that have been received on this interface. Includes both good and bad normal priority frames, as well as normal priority training frames and normal priority frames which were priority promoted.")
_Dot12InNormPriorityOctets_Type = Counter32
_Dot12InNormPriorityOctets_Object = MibTableColumn
dot12InNormPriorityOctets = _Dot12InNormPriorityOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 4),
    _Dot12InNormPriorityOctets_Type()
)
dot12InNormPriorityOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InNormPriorityOctets.setStatus("current")
if mibBuilder.loadTexts:
    dot12InNormPriorityOctets.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aNormalPriorityOctetsReceived.")
if mibBuilder.loadTexts:
    dot12InNormPriorityOctets.setDescription("This object is a count of the number of octets contained in normal priority frames that have been received on this interface. This counter is incremented by OctetCount for each frame received on this interface which is counted by dot12InNormPriorityFrames. Note that this counter will roll over very quickly. It is provided for backward compatibility for Network Management protocols that do not support 64 bit counters (e.g. SNMP version 1).")
_Dot12InIPMErrors_Type = Counter32
_Dot12InIPMErrors_Object = MibTableColumn
dot12InIPMErrors = _Dot12InIPMErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 5),
    _Dot12InIPMErrors_Type()
)
dot12InIPMErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InIPMErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot12InIPMErrors.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aIPMFramesReceived.")
if mibBuilder.loadTexts:
    dot12InIPMErrors.setDescription("This object is a count of the number of frames that have been received on this interface with an invalid packet marker and no PMI errors. A repeater will write an invalid packet marker to the end of a frame containing errors as it is forwarded through the repeater to the other ports. This counter is incremented by one for each frame received on this interface which has had an invalid packet marker added to the end of the frame.")
_Dot12InOversizeFrameErrors_Type = Counter32
_Dot12InOversizeFrameErrors_Object = MibTableColumn
dot12InOversizeFrameErrors = _Dot12InOversizeFrameErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 6),
    _Dot12InOversizeFrameErrors_Type()
)
dot12InOversizeFrameErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InOversizeFrameErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot12InOversizeFrameErrors.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aOversizeFramesReceived.")
if mibBuilder.loadTexts:
    dot12InOversizeFrameErrors.setDescription("This object is a count of oversize frames received on this interface. This counter is incremented by one for each frame received on his interface whose OctetCount is larger than the maximum legal frame size. The frame size which causes this counter to increment is dependent on the current framing type.")
_Dot12InDataErrors_Type = Counter32
_Dot12InDataErrors_Object = MibTableColumn
dot12InDataErrors = _Dot12InDataErrors_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 7),
    _Dot12InDataErrors_Type()
)
dot12InDataErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InDataErrors.setStatus("current")
if mibBuilder.loadTexts:
    dot12InDataErrors.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aDataErrorFramesReceived.")
if mibBuilder.loadTexts:
    dot12InDataErrors.setDescription("This object is a count of errored frames received on this interface. This counter is incremented by one for each frame received on this interface with any of the following errors: bad FCS (with no IPM), PMI errors (excluding frames with an IPM as the only PMI error), undersize, bad start of frame delimiter, or bad end of packet marker. Does not include frames counted by dot12InIPMErrors, dot12InNullAddressedFrames, or dot12InOversizeFrameErrors. This counter indicates problems with the cable directly attached to this interface, while dot12InIPMErrors indicates problems with remote cables.")
_Dot12InNullAddressedFrames_Type = Counter32
_Dot12InNullAddressedFrames_Object = MibTableColumn
dot12InNullAddressedFrames = _Dot12InNullAddressedFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 8),
    _Dot12InNullAddressedFrames_Type()
)
dot12InNullAddressedFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12InNullAddressedFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot12InNullAddressedFrames.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aNullAddressedFramesReceived.")
if mibBuilder.loadTexts:
    dot12InNullAddressedFrames.setDescription("This object is a count of null addressed frames received on this interface. This counter is incremented by one for each frame received on this interface with a destination MAC address consisting of all zero bits. Both void and training frames are included in this counter. Note that since this station would normally not receive null addressed frames, this counter is only incremented when this station is operating in promiscuous mode or in training.")
_Dot12OutHighPriorityFrames_Type = Counter32
_Dot12OutHighPriorityFrames_Object = MibTableColumn
dot12OutHighPriorityFrames = _Dot12OutHighPriorityFrames_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 9),
    _Dot12OutHighPriorityFrames_Type()
)
dot12OutHighPriorityFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12OutHighPriorityFrames.setStatus("current")
if mibBuilder.loadTexts:
    dot12OutHighPriorityFrames.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aHighPriorityFramesTransmitted.")
if mibBuilder.loadTexts:
    dot12OutHighPriorityFrames.setDescription("This counter is incremented by one for each high priority frame successfully transmitted out this interface.")
_Dot12OutHighPriorityOctets_Type = Counter32
_Dot12OutHighPriorityOctets_Object = MibTableColumn
dot12OutHighPriorityOctets = _Dot12OutHighPriorityOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 10),
    _Dot12OutHighPriorityOctets_Type()
)
dot12OutHighPriorityOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12OutHighPriorityOctets.setStatus("current")
if mibBuilder.loadTexts:
    dot12OutHighPriorityOctets.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aHighPriorityOctetsTransmitted.")
if mibBuilder.loadTexts:
    dot12OutHighPriorityOctets.setDescription("This counter is incremented by OctetCount for each frame counted by dot12OutHighPriorityFrames. Note that this counter will roll over very quickly. It is provided for backward compatibility for Network Management protocols that do not support 64 bit counters (e.g. SNMP version 1).")
_Dot12TransitionIntoTrainings_Type = Counter32
_Dot12TransitionIntoTrainings_Object = MibTableColumn
dot12TransitionIntoTrainings = _Dot12TransitionIntoTrainings_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 11),
    _Dot12TransitionIntoTrainings_Type()
)
dot12TransitionIntoTrainings.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12TransitionIntoTrainings.setStatus("current")
if mibBuilder.loadTexts:
    dot12TransitionIntoTrainings.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aTransitionsIntoTraining.")
if mibBuilder.loadTexts:
    dot12TransitionIntoTrainings.setDescription("This object is a count of the number of times this interface has entered the training state. This counter is incremented by one each time dot12Status transitions to 'linkFailure' from any state other than 'opening' or 'openFailure'.")
_Dot12HCInHighPriorityOctets_Type = Counter64
_Dot12HCInHighPriorityOctets_Object = MibTableColumn
dot12HCInHighPriorityOctets = _Dot12HCInHighPriorityOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 12),
    _Dot12HCInHighPriorityOctets_Type()
)
dot12HCInHighPriorityOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12HCInHighPriorityOctets.setStatus("current")
if mibBuilder.loadTexts:
    dot12HCInHighPriorityOctets.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aHighPriorityOctetsReceived.")
if mibBuilder.loadTexts:
    dot12HCInHighPriorityOctets.setDescription("This object is a count of the number of octets contained in high priority frames that have been received on this interface. This counter is incremented by OctetCount for each frame received on this interface which is counted by dot12InHighPriorityFrames. This counter is a 64 bit version of dot12InHighPriorityOctets. It should be used by Network Management protocols which support 64 bit counters (e.g. SNMPv2).")
_Dot12HCInNormPriorityOctets_Type = Counter64
_Dot12HCInNormPriorityOctets_Object = MibTableColumn
dot12HCInNormPriorityOctets = _Dot12HCInNormPriorityOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 13),
    _Dot12HCInNormPriorityOctets_Type()
)
dot12HCInNormPriorityOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12HCInNormPriorityOctets.setStatus("current")
if mibBuilder.loadTexts:
    dot12HCInNormPriorityOctets.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aNormalPriorityOctetsReceived.")
if mibBuilder.loadTexts:
    dot12HCInNormPriorityOctets.setDescription("This object is a count of the number of octets contained in normal priority frames that have been received on this interface. This counter is incremented by OctetCount for each frame received on this interface which is counted by dot12InNormPriorityFrames. This counter is a 64 bit version of dot12InNormPriorityOctets. It should be used by Network Management protocols which support 64 bit counters (e.g. SNMPv2).")
_Dot12HCOutHighPriorityOctets_Type = Counter64
_Dot12HCOutHighPriorityOctets_Object = MibTableColumn
dot12HCOutHighPriorityOctets = _Dot12HCOutHighPriorityOctets_Object(
    (1, 3, 6, 1, 2, 1, 10, 45, 1, 2, 1, 14),
    _Dot12HCOutHighPriorityOctets_Type()
)
dot12HCOutHighPriorityOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dot12HCOutHighPriorityOctets.setStatus("current")
if mibBuilder.loadTexts:
    dot12HCOutHighPriorityOctets.setReference("IEEE Standard 802.12-1995, 13.2.5.2.1, aHighPriorityOctetsTransmitted.")
if mibBuilder.loadTexts:
    dot12HCOutHighPriorityOctets.setDescription("This counter is incremented by OctetCount for each frame counted by dot12OutHighPriorityFrames. This counter is a 64 bit version of dot12OutHighPriorityOctets. It should be used by Network Management protocols which support 64 bit counters (e.g. SNMPv2).")
_Dot12Conformance_ObjectIdentity = ObjectIdentity
dot12Conformance = _Dot12Conformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 45, 2)
)
_Dot12Compliances_ObjectIdentity = ObjectIdentity
dot12Compliances = _Dot12Compliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 45, 2, 1)
)
_Dot12Groups_ObjectIdentity = ObjectIdentity
dot12Groups = _Dot12Groups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 45, 2, 2)
)

# Managed Objects groups

dot12ConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 45, 2, 2, 1)
)
dot12ConfigGroup.setObjects(
      *(("DOT12-IF-MIB", "dot12DesiredFramingType"),
        ("DOT12-IF-MIB", "dot12FramingCapability"),
        ("DOT12-IF-MIB", "dot12DesiredPromiscStatus"),
        ("DOT12-IF-MIB", "dot12TrainingVersion"),
        ("DOT12-IF-MIB", "dot12LastTrainingConfig"),
        ("DOT12-IF-MIB", "dot12Commands"),
        ("DOT12-IF-MIB", "dot12Status"),
        ("DOT12-IF-MIB", "dot12CurrentFramingType"),
        ("DOT12-IF-MIB", "dot12ControlMode"))
)
if mibBuilder.loadTexts:
    dot12ConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot12ConfigGroup.setDescription("A collection of objects for managing the status and configuration of IEEE 802.12 interfaces.")

dot12StatsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 45, 2, 2, 2)
)
dot12StatsGroup.setObjects(
      *(("DOT12-IF-MIB", "dot12InHighPriorityFrames"),
        ("DOT12-IF-MIB", "dot12InHighPriorityOctets"),
        ("DOT12-IF-MIB", "dot12InNormPriorityFrames"),
        ("DOT12-IF-MIB", "dot12InNormPriorityOctets"),
        ("DOT12-IF-MIB", "dot12InIPMErrors"),
        ("DOT12-IF-MIB", "dot12InOversizeFrameErrors"),
        ("DOT12-IF-MIB", "dot12InDataErrors"),
        ("DOT12-IF-MIB", "dot12InNullAddressedFrames"),
        ("DOT12-IF-MIB", "dot12OutHighPriorityFrames"),
        ("DOT12-IF-MIB", "dot12OutHighPriorityOctets"),
        ("DOT12-IF-MIB", "dot12TransitionIntoTrainings"),
        ("DOT12-IF-MIB", "dot12HCInHighPriorityOctets"),
        ("DOT12-IF-MIB", "dot12HCInNormPriorityOctets"),
        ("DOT12-IF-MIB", "dot12HCOutHighPriorityOctets"))
)
if mibBuilder.loadTexts:
    dot12StatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    dot12StatsGroup.setDescription("A collection of objects providing statistics for IEEE 802.12 interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

dot12Compliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 45, 2, 1, 1)
)
dot12Compliance.setObjects(
      *(("DOT12-IF-MIB", "dot12ConfigGroup"),
        ("DOT12-IF-MIB", "dot12StatsGroup"))
)
if mibBuilder.loadTexts:
    dot12Compliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    dot12Compliance.setDescription("The compliance statement for managed network entities that have 802.12 interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "DOT12-IF-MIB",
    **{"dot12MIB": dot12MIB,
       "dot12MIBObjects": dot12MIBObjects,
       "dot12ConfigTable": dot12ConfigTable,
       "dot12ConfigEntry": dot12ConfigEntry,
       "dot12CurrentFramingType": dot12CurrentFramingType,
       "dot12DesiredFramingType": dot12DesiredFramingType,
       "dot12FramingCapability": dot12FramingCapability,
       "dot12DesiredPromiscStatus": dot12DesiredPromiscStatus,
       "dot12TrainingVersion": dot12TrainingVersion,
       "dot12LastTrainingConfig": dot12LastTrainingConfig,
       "dot12Commands": dot12Commands,
       "dot12Status": dot12Status,
       "dot12ControlMode": dot12ControlMode,
       "dot12StatTable": dot12StatTable,
       "dot12StatEntry": dot12StatEntry,
       "dot12InHighPriorityFrames": dot12InHighPriorityFrames,
       "dot12InHighPriorityOctets": dot12InHighPriorityOctets,
       "dot12InNormPriorityFrames": dot12InNormPriorityFrames,
       "dot12InNormPriorityOctets": dot12InNormPriorityOctets,
       "dot12InIPMErrors": dot12InIPMErrors,
       "dot12InOversizeFrameErrors": dot12InOversizeFrameErrors,
       "dot12InDataErrors": dot12InDataErrors,
       "dot12InNullAddressedFrames": dot12InNullAddressedFrames,
       "dot12OutHighPriorityFrames": dot12OutHighPriorityFrames,
       "dot12OutHighPriorityOctets": dot12OutHighPriorityOctets,
       "dot12TransitionIntoTrainings": dot12TransitionIntoTrainings,
       "dot12HCInHighPriorityOctets": dot12HCInHighPriorityOctets,
       "dot12HCInNormPriorityOctets": dot12HCInNormPriorityOctets,
       "dot12HCOutHighPriorityOctets": dot12HCOutHighPriorityOctets,
       "dot12Conformance": dot12Conformance,
       "dot12Compliances": dot12Compliances,
       "dot12Compliance": dot12Compliance,
       "dot12Groups": dot12Groups,
       "dot12ConfigGroup": dot12ConfigGroup,
       "dot12StatsGroup": dot12StatsGroup}
)
